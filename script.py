import requests


url = "https://myworkspace.atlassian.net/rest/api/2/project" # you need to replace myworkspace with your subdomain in JIRA

# You need to provide your email and your token here, this is random email and token.
email = "myemail@gmail.com"
token = "alksfn;asjnckjnsad;ljn;ljn;alkdnfj;asdkfhkjsdhfkjhdsfjh"

headers = {
    "Accept": "application/json",
    "content-type": "application/json"
}

response = requests.get(url, auth=(email,token), headers=headers)

print (response.json())