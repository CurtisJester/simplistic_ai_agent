# Easy to use AI Coding Assistant (Baby-level)

This AI Coding assistant can (with a hefty delay because of rate-limits) use gemini-2.5-flash to perform
basic AI requests with access to four functions.

Hardcoded into the functions/call_function.py file is a TODO that references
the working directory that the AI "exists" in so that if a file is outside This
boundary an error occurs.

## Setup

You'll have to create an env file and setup your gemini-2.5-flash key using GEMINI_API_KEY.
It's expected to be in the same dir.

## Operation

We used UV for this project so a general use would be "uv run main.py <prompt>"
Prompt can make use of these general functions
* get_file_content | Given a file path, print the file contents.
* get_files_info | Given a directory, print the files/dirs in that directory.
* run_python_file | Run the python file given, with optional arguments.
* write_file | Write the contents arg to the file at the given path.

### Proven use case

Hard code a simple bug into the calculator 'module' that contains a pkg dir with the guts
of the calculator. The example we used was to change the precedence of mathematical operators
like "+" to be higher in importance than "*". Prompting the AI to explain the bug and make the
change results in a newly written file and corrected code.
