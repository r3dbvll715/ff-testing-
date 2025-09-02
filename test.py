import subprocess
import pyperclip
import os

# Read the text from the clipboard
text = pyperclip.paste()

# Split the text into lines
lines = text.split('\n')

# Add "Verify" or "Verify if" to each line that is not blank or already starts with "Verify" or "Verify if"
result_lines = []
for i in range(len(lines)):
    if lines[i].strip() != '':
        if lines[i].strip().startswith("If"):
            result_lines.append("Verify " + lines[i].strip())
        elif lines[i].strip().startswith("Verify"):
            result_lines.append(lines[i].strip())
        else:
            result_lines.append("Verify if " + lines[i].strip())

# Join the lines back into a single string, excluding the "Verify if ---" lines
result = '\n\n'.join(result_line for result_line in result_lines if result_line != "Verify if ---")

# Copy the modified text to the clipboard
pyperclip.copy(result)

# Save the modified text to a file
filename = "Test Cases.txt"
with open(filename, 'w') as f:
    f.write(result)

# Open the file with the default application
if os.name == 'nt':
    os.startfile(filename)
elif os.name == 'posix':
    subprocess.call(('open', filename))

# Print a message to indicate success
print("Test Cases have been modified, copied to clipboard, and saved to file " + filename + ".")
