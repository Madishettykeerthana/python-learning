import requests
userid = int(input("enter the userid: "))
try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": userid})
    response.raise_for_status()
    data=response.json()
    if data:
            for post in data:
                  print(post["title"])
    else:
            print("no posts found!")
except requests.RequestException:
       print("Something went wrong!")