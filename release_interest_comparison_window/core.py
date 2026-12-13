
from datetime import date

def run(data):
    series=[]
    for key in ("first","second"):
        records=data[key]
        if not isinstance(records,dict) or len(records)>366:
            raise ValueError("series")
        for day,count in records.items():
            if date.fromisoformat(day).isoformat()!=day or type(count) is not int or count<0:
                raise ValueError("day or count")
        series.append(records)
    left,right=series
    common=left.keys()&right.keys()
    return dict(common_days=sorted(common),first_only=sorted(left.keys()-right.keys()),
                second_only=sorted(right.keys()-left.keys()),
                first_total=sum(left[k] for k in common),second_total=sum(right[k] for k in common),
                observed_delta=sum(right[k]-left[k] for k in common) if common else None)
