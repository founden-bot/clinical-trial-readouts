"""Look up a single published paper using the public NewScience MCP server.

    python3 inspect_paper.py 33567185
    python3 inspect_paper.py 10.1056/NEJMoa2032183 > paper.json

Standard library only. Sends the public identifier to NewScience for lookup.
Do not pass private notes. This script never signs in or subscribes you.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

SERVER = "https://newscience.ac/api/mcp/trial-publications"
PROTOCOL = "2025-03-26"


def rpc(method, params, number=None):
    payload = {"jsonrpc": "2.0", "method": method, "params": params}
    if number is not None:
        payload["id"] = number
    request = urllib.request.Request(SERVER, json.dumps(payload).encode(), {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "clinical-trial-readouts/1.0",
    })
    with urllib.request.urlopen(request, timeout=60) as response:
        if number is None:
            return
        answer = json.load(response)
    if answer.get("id") != number or "result" not in answer:
        raise ValueError("No matching response from the connector.")
    return answer["result"]


def from_client(link, pmid):
    # Mark links opened from this example separately from an assistant's answer.
    url = urllib.parse.urlsplit(link)
    if url.scheme != "https" or url.netloc != "newscience.ac":
        raise ValueError("Unexpected record address.")
    query = "utm_source=github&utm_medium=example&utm_campaign=paper_evidence"
    category = "worked_example" if pmid == "33567185" else "other_paper"
    return url._replace(query=query + "&utm_content=" + category).geturl()


def inspect_paper(identifier):
    if not re.fullmatch(r"[1-9][0-9]{0,9}|10\.[0-9]{4,9}/[a-zA-Z0-9._;()/:+-]+", identifier) or len(identifier) > 180:
        raise ValueError("Pass just one PMID or DOI, for example 33567185.")
    info = rpc("initialize", {
        "protocolVersion": PROTOCOL, "capabilities": {},
        "clientInfo": {"name": "clinical-trial-readouts", "version": "1.0"},
    }, 1)
    if info["protocolVersion"] != PROTOCOL:
        raise ValueError("The server returned a different protocol version.")
    rpc("notifications/initialized", {})
    tools = {item["name"] for item in rpc("tools/list", {}, 2)["tools"]}
    if "inspect_paper_evidence" in tools:
        name, args = "inspect_paper_evidence", {"id": identifier}
    elif "find_trials_for_publications" in tools:
        name, args = "find_trials_for_publications", {"ids": [identifier]}
    else:
        raise ValueError("This server has no paper lookup.")
    result = rpc("tools/call", {"name": name, "arguments": args}, 3)
    data = json.loads(result["content"][0]["text"])
    if result.get("isError") or data.get("error"):
        raise ValueError(json.dumps(data))
    if name == "find_trials_for_publications":
        if len(data["articles"]) != 1:
            raise ValueError("No unique PubMed match. Check the identifier and try one PMID.")
        pmid = data["articles"][0]["pmid"]
        data["page"] = from_client("https://newscience.ac/pubmed-to-nct#" + pmid, pmid)
        data["scope"] = "This server version returns trial matches and posting dates only. Group tables and citations were not checked."
    else:
        pmid = data["paper"]["pmid"]
        registry = data["registry"]
        registry["review_and_export"] = from_client(registry["review_and_export"], pmid)
        for trial in registry["trials"]:
            for key in ("results_and_excel", "review_and_track"):
                if key in trial:
                    trial[key] = from_client(trial[key], pmid)
        citations = data["citations"]
        citations["review_and_follow"] = from_client(citations["review_and_follow"], pmid)
    return {"tool": name, "source": SERVER, **data}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check one PMID or DOI against the clinical trial registry.")
    parser.add_argument("identifier", help="One PMID or DOI, without a URL")
    try:
        print(json.dumps(inspect_paper(parser.parse_args().identifier), indent=2))
    except (ValueError, KeyError, IndexError, OSError, urllib.error.URLError) as exc:
        sys.exit("Paper lookup failed. " + str(exc))
