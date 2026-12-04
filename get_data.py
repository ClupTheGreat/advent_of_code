from requests.models import Response
import requests
import argparse

parser = argparse.ArgumentParser()

parser.add_argument('-l', '--link')
parser.add_argument('-o', '--output')

args = parser.parse_args()

link_to_url = ""
output_file_name = "output.txt"

if args.link:
    if args.link == "" or args.link == " " or args.link == None:
        parser.error("Please provide an input link with --l or --link")
    else:
        link_to_url = args.link
        data_provided: Response = requests.get(link_to_url)
        print(data_provided.text)
else:
    parser.error("Please provide an input link with --l or --link")