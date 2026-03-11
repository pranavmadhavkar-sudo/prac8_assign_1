with open("input.txt", "r") as source_file:
    content = source_file.read()

upper_content = content.upper()

with open("output.txt", "w") as destination_file:
    destination_file.write(upper_content)

print("File copied successfully with uppercase content.")