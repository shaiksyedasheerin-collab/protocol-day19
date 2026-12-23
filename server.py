import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--name", required=True, help = "Enter the server name: ")
parser.add_argument("--port", required=True, type=int, help = "Enter the Server port: ")

args = parser.parse_args()

print("Server Name: ", args.name)
print("Server Port: ", args.port)
