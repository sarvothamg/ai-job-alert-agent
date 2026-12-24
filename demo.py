import argparse, json
from pathlib import Path
from lab import *

def run(data):
    return job_alert(data['jobs'],data['skills'],today=data['today'])

def main():
    parser=argparse.ArgumentParser(description="AI Job Alert — Offline Ranking")
    parser.add_argument("fixture",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    result=run(json.loads(args.fixture.read_text(encoding="utf-8")))
    output=result if isinstance(result,str) else json.dumps(result,indent=2)+"\n"
    if args.output: args.output.write_text(output,encoding="utf-8")
    else: print(output)

if __name__=="__main__": main()
