def ask():
    name = input("file name: ").strip()
    inp = name.lower()
    Det(inp)

def Det(n):
    if n.endswith(".jpeg"):
        print("image/jpeg")
    elif n.endswith(".gif"):
        print("image/gif")
    elif n.endswith(".zip"):
        print("application/zip")
    elif n.endswith(".jpg"):
            print("image/jpeg")
    elif n.endswith(".txt"):
            print("text/plain")
    elif n.endswith(".png"):
            print("image/png")
    elif n.endswith(".pdf"):
            print("application/pdf")
    else:
          print("application/octet-stream")

ask()
