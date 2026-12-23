import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--name", required=True, type=str, help = "Enter the Server Name: ")
parser.add_argument("--port", required=True, type=int, help = "Enter the Server Port Number: ")
parser.add_argument("--status", required=True, choices=["active", "inactive"])

args = parser.parse_args()

print("Server Name: ", args.name)
print("Server Port: ", args.port)
print("Server Status: ", args.status)

print("Program Finished")
