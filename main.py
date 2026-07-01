import argparse,json
from parsers.csv_reader import read_csv
from parsers.resume_parser import parse_resume
from transformers.merge import merge
from utils.export import export_json
p=argparse.ArgumentParser();p.add_argument("--csv");p.add_argument("--resume");a=p.parse_args()
c=read_csv(a.csv);r=parse_resume(a.resume);export_json(merge(c,r),"output/profile.json");print("Done")