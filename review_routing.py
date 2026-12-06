import argparse
import json
def route(fields: dict,threshold: float=.8) -> list[dict]:
    if not 0<=threshold<=1: raise ValueError("Invalid threshold")
    output=[]
    for name,item in sorted(fields.items()):
        confidence=float(item["confidence"])
        if not 0<=confidence<=1: raise ValueError("Invalid confidence")
        value=item.get("value")
        output.append({"field":name,"value":value,"confidence":confidence,"decision":"review" if confidence<threshold or value is None else "accept"})
    return output
def main():
    p=argparse.ArgumentParser();p.add_argument("--fields",default='{"amount":{"value":800,"confidence":0.7}}');p.add_argument("--threshold",type=float,default=.8)
    a=p.parse_args();print(json.dumps(route(json.loads(a.fields),a.threshold),indent=2))
if __name__=="__main__": main()
