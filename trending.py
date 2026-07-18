import argparse
import  requests


parser=argparse.ArgumentParser(description="")
parser.add_argument("--language" ,default="python")
parser.add_argument("--created" ,default="2025-01-01")
parser.add_argument("--limit",default=10 , type =int)
parser.add_argument("--sort", choices=["stars","forks","updated"] ,default="stars")
args = parser.parse_args()

url = f"""https://api.github.com/search/repositories?q=language:{args.language}+created:>{args.created}&sort={args.sort}&order=desc"""
response = requests.get(url)

data = response.json() 

for i , repo in enumerate(data["items"][:args.limit]): 
  print(f"{i+1}. {repo['full_name']} - ⭐ {repo['stargazers_count']}")
  print(f"  {repo['html_url']}")


print(args.language)
print(args.limit)
print(args.created)

# print(type(args.limit))