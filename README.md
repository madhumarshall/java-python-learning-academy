# Java + Python Learning Academy

A single, no-dependency learning application for Java and Python from language
fundamentals through concurrency, runtime internals, security, production
engineering and version timelines.

Use either the command-line academy or the local browser academy. Every topic
provides concept, purpose, use cases, cautions and a complete code example.

## Included learning scope

Java:

- JVM/JDK, syntax, types, operators, control flow, arrays and strings
- OOP, interfaces, immutability, records and sealed hierarchies
- Collections, generics, streams, Optional and comparators
- Exceptions, try-with-resources, NIO and serialization
- Lambdas, method references and CompletableFuture
- Threads, executors, locks, atomics, concurrent collections and parallelism
- Virtual threads and structured-concurrency guidance
- HTTP, modules, build tools, tests, logging and observability
- GC, JFR/profiling and secure coding
- Version guide for Java 8 through Java 27

Python:

- Interpreter, syntax, numbers, strings, control flow and functions
- Lists, tuples, mappings, sets, collections and comprehensions
- Classes, dataclasses, inheritance, descriptors, decorators and Protocols
- Iteration, generators and context managers
- Exceptions, files, JSON, CSV and safe serialization
- Typing, runtime validation and data contracts
- Threads, thread/process pools, asyncio, cancellation and free-threaded mode
- Modules, packaging, HTTP, tests, logging and observability
- Profiling, memory, garbage collection and security
- Version guide for Python 3.8 through Python 3.15

The curriculum is broad rather than an exhaustive copy of every API. Feature
availability is tied to the version shown on the topic. Release information is
verified through Java 27 and Python 3.15, the stable releases available in
December 2026. Preview/incubator features should still be checked against the
exact runtime's release notes before migration.

Version reference pages:

- OpenJDK: `https://openjdk.org/projects/jdk/25/`,
  `https://openjdk.org/projects/jdk/26/`,
  `https://openjdk.org/projects/jdk/27/`
- Python: `https://docs.python.org/3.14/whatsnew/3.14.html`,
  `https://docs.python.org/3.15/whatsnew/3.15.html`

## Command-line academy

PowerShell:

```powershell
python C:\Agents\javalearning\javaAndpythonlearning\runManually.py
```

Git Bash:

```bash
python /c/Agents/javalearning/javaAndpythonlearning/runManually.py
```

Ubuntu/WSL:

```bash
python3 /mnt/c/Agents/javalearning/javaAndpythonlearning/runManually.py
```

Menus provide:

1. Java or Python selection
2. Group/track selection
3. Topic selection
4. Understand, full code, copy, run and Next
5. Back and Quit in every navigation menu

Search is available from the main menu.

Direct commands:

```powershell
python C:\Agents\javalearning\javaAndpythonlearning\runManually.py --list --language java
python C:\Agents\javalearning\javaAndpythonlearning\runManually.py --language java --topic virtual-threads --show
python C:\Agents\javalearning\javaAndpythonlearning\runManually.py --language python --topic asyncio --run
python C:\Agents\javalearning\javaAndpythonlearning\runManually.py --language python --topic decorators --copy
python C:\Agents\javalearning\javaAndpythonlearning\runManually.py --doctor
```

Examples execute only from the built-in catalog. Java execution requires JDK
`javac` and `java`; Python examples use the current Python interpreter.

## Browser academy

Default browser:

```powershell
python C:\Agents\javalearning\javaAndpythonlearning\runManuallyUi.py
```

Chrome:

```powershell
python C:\Agents\javalearning\javaAndpythonlearning\runManuallyUi.py --browser chrome
```

Firefox/Mozilla:

```powershell
python C:\Agents\javalearning\javaAndpythonlearning\runManuallyUi.py --browser firefox
```

Git Bash:

```bash
python /c/Agents/javalearning/javaAndpythonlearning/runManuallyUi.py --browser chrome
```

Ubuntu/WSL:

```bash
python3 /mnt/c/Agents/javalearning/javaAndpythonlearning/runManuallyUi.py --browser firefox
```

The local server uses `127.0.0.1:8765` by default. In the browser:

- switch Java/Python
- filter by group
- search topics
- use Previous/Next
- copy the complete example
- execute the example and view stdout/stderr
- select Quit to stop the server

Choose another port or prevent automatic browser launch:

```powershell
python C:\Agents\javalearning\javaAndpythonlearning\runManuallyUi.py --port 0 --no-browser
```

## Tests

```powershell
python -m unittest discover -s C:\Agents\javalearning\javaAndpythonlearning\tests -v
```

## Files

- `catalog.py`: grouped topic curriculum and examples
- `runtime_tools.py`: bounded Java/Python execution and clipboard support
- `runManually.py`: terminal navigation
- `runManuallyUi.py`: local browser launcher
- `web_server.py`: catalog and safe built-in-example APIs
- `static/`: browser UI
- `tests/`: catalog, runtime, CLI and API tests
