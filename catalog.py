from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable


@dataclass(frozen=True)
class Topic:
    id: str
    language: str
    group: str
    title: str
    level: str
    introduced: str
    summary: str
    purpose: str
    use_cases: tuple[str, ...]
    cautions: tuple[str, ...]
    example: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "language": self.language,
            "group": self.group,
            "title": self.title,
            "level": self.level,
            "introduced": self.introduced,
            "summary": self.summary,
            "purpose": self.purpose,
            "useCases": list(self.use_cases),
            "cautions": list(self.cautions),
            "example": self.example,
        }


def topic(
    language: str,
    group: str,
    identifier: str,
    title: str,
    level: str,
    introduced: str,
    summary: str,
    purpose: str,
    use_cases: Iterable[str],
    cautions: Iterable[str],
    example: str,
) -> Topic:
    return Topic(
        identifier,
        language,
        group,
        title,
        level,
        introduced,
        summary,
        purpose,
        tuple(use_cases),
        tuple(cautions),
        example.strip() + "\n",
    )


JAVA = []
PYTHON = []


def java(
    group: str,
    identifier: str,
    title: str,
    summary: str,
    purpose: str,
    example: str,
    *,
    level: str = "fundamentals",
    introduced: str = "Java 1",
    uses: Iterable[str] = ("General application development",),
    cautions: Iterable[str] = ("Choose clarity before cleverness.",),
) -> None:
    JAVA.append(
        topic(
            "java", group, identifier, title, level, introduced, summary, purpose,
            uses, cautions, example,
        )
    )


def python(
    group: str,
    identifier: str,
    title: str,
    summary: str,
    purpose: str,
    example: str,
    *,
    level: str = "fundamentals",
    introduced: str = "Python 3",
    uses: Iterable[str] = ("General application development",),
    cautions: Iterable[str] = ("Prefer readable, explicit code.",),
) -> None:
    PYTHON.append(
        topic(
            "python", group, identifier, title, level, introduced, summary, purpose,
            uses, cautions, example,
        )
    )


java(
    "Language and Runtime Basics", "java-platform", "Java platform, JDK, JRE and JVM",
    "Java source is compiled to platform-neutral bytecode and executed by the JVM with its standard library and tools.",
    "Understand compile, load, verify, execute, JIT and runtime behavior.",
    """public class Main {
    public static void main(String[] args) {
        System.out.println("Java " + System.getProperty("java.version"));
        System.out.println("Runtime: " + System.getProperty("java.runtime.name"));
    }
}""",
    uses=("Developing portable server, desktop, mobile and tooling applications",),
    cautions=("JDK is for development; deploy a supported JRE/runtime image when appropriate.",),
)
java(
    "Language and Runtime Basics", "java-syntax", "Program structure and syntax",
    "A Java application uses packages, imports, declarations, types, members and an entry point.",
    "Navigate a Java source file and understand compilation units.",
    """package demo;

public class Main {
    public static void main(String[] args) {
        String message = "Hello, Java";
        System.out.println(message);
    }
}""",
)
java(
    "Language and Runtime Basics", "variables-types", "Variables, primitive types and literals",
    "Java has byte, short, int, long, float, double, boolean and char primitives plus reference types.",
    "Represent data precisely and avoid overflow and unintended conversion.",
    """public class Main {
    public static void main(String[] args) {
        int users = 2_000;
        double ratio = 0.25;
        char grade = 'A';
        boolean active = true;
        System.out.println(users + " " + ratio + " " + grade + " " + active);
    }
}""",
    cautions=("Integers have fixed width; division and floating-point comparison need care.",),
)
java(
    "Language and Runtime Basics", "operators", "Operators and expressions",
    "Arithmetic, comparison, logical, bitwise, assignment and ternary operators build expressions.",
    "Compute and decide without hidden side effects.",
    """public class Main {
    public static void main(String[] args) {
        int score = 82;
        boolean passed = score >= 70 && score <= 100;
        String result = passed ? "PASS" : "FAIL";
        System.out.println(result);
    }
}""",
)
java(
    "Language and Runtime Basics", "control-flow", "Selection, loops and control flow",
    "if, switch, for, while, do-while, break, continue and yield direct execution.",
    "Implement decisions and repetition safely.",
    """public class Main {
    public static void main(String[] args) {
        for (int number = 1; number <= 5; number++) {
            if (number % 2 == 0) continue;
            System.out.println(number);
        }
    }
}""",
)
java(
    "Language and Runtime Basics", "methods", "Methods, parameters and return values",
    "Methods encapsulate named behavior and accept values by copy, including reference values.",
    "Create reusable behavior with clear inputs and outputs.",
    """public class Main {
    static int square(int number) {
        return number * number;
    }

    public static void main(String[] args) {
        System.out.println(square(6));
    }
}""",
)
java(
    "Language and Runtime Basics", "arrays", "Arrays and multidimensional arrays",
    "Arrays store a fixed-size, indexed sequence of one declared type.",
    "Use predictable contiguous indexed storage.",
    """import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] values = {4, 1, 3};
        Arrays.sort(values);
        System.out.println(Arrays.toString(values));
    }
}""",
)
java(
    "Language and Runtime Basics", "strings", "Strings, StringBuilder and text blocks",
    "String values are immutable; builders and Java text blocks support efficient or readable text construction.",
    "Represent, join, search, transform and format text.",
    """public class Main {
    public static void main(String[] args) {
        StringBuilder query = new StringBuilder("SELECT * FROM users");
        query.append(" WHERE active = true");
        String json = \"\"\"
                {\"active\": true}
                \"\"\";
        System.out.println(query);
        System.out.println(json);
    }
}""",
    introduced="Java 15+ for text blocks",
)
java(
    "Object-Oriented Programming", "classes", "Classes, fields, constructors and access",
    "A class combines state and behavior; constructors establish valid state.",
    "Model a domain concept with an explicit lifecycle.",
    """public class Main {
    static class Account {
        private final String id;
        Account(String id) { this.id = id; }
        String id() { return id; }
    }
    public static void main(String[] args) {
        System.out.println(new Account("A-1").id());
    }
}""",
)
java(
    "Object-Oriented Programming", "inheritance-polymorphism", "Inheritance and polymorphism",
    "Subtypes can replace base types through overridden virtual dispatch while sharing contracts.",
    "Express substitutable behavior and common protocols.",
    """public class Main {
    interface Speaker { String speak(); }
    static class Alert implements Speaker {
        public String speak() { return "Beep"; }
    }
    public static void main(String[] args) {
        Speaker speaker = new Alert();
        System.out.println(speaker.speak());
    }
}""",
)
java(
    "Object-Oriented Programming", "interfaces-abstract", "Interfaces, default methods and abstract classes",
    "Interfaces define capabilities; abstract classes share partial implementation and state.",
    "Design stable contracts while choosing the right extension mechanism.",
    """public class Main {
    interface Named {
        String name();
        default String label() { return "Name: " + name(); }
    }
    static class User implements Named {
        public String name() { return "Ada"; }
    }
    public static void main(String[] args) { System.out.println(new User().label()); }
}""",
    introduced="Java 8 default methods",
)
java(
    "Object-Oriented Programming", "encapsulation-records", "Encapsulation, immutability and records",
    "Encapsulation hides representation; immutable types constrain state, and records generate value carriers.",
    "Build safer domain and transport data.",
    """public class Main {
    record Point(int x, int y) {}
    public static void main(String[] args) {
        Point point = new Point(2, 3);
        System.out.println(point);
    }
}""",
    introduced="Java 16 records",
)
java(
    "Object-Oriented Programming", "sealed-patterns", "Sealed classes and exhaustive modeling",
    "Sealed hierarchies explicitly restrict permitted subtypes for controlled domain modeling.",
    "Close a type hierarchy and make exhaustive decisions.",
    """public class Main {
    sealed interface Shape permits Circle, Box {}
    record Circle(int radius) implements Shape {}
    record Box(int size) implements Shape {}
    public static void main(String[] args) {
        Shape shape = new Circle(3);
        System.out.println(shape.getClass().getSimpleName());
    }
}""",
    introduced="Java 17",
)
java(
    "Object-Oriented Programming", "object-contracts", "equals, hashCode, toString and compareTo",
    "Value contracts affect collections, sorting and identity; related contracts must remain consistent.",
    "Use business equality and stable collection keys.",
    """import java.util.HashSet;

public class Main {
    record UserId(String value) {}
    public static void main(String[] args) {
        var ids = new HashSet<UserId>();
        ids.add(new UserId("u-1"));
        ids.add(new UserId("u-1"));
        System.out.println(ids.size());
    }
}""",
)
java(
    "Collections and Generics", "collections", "List, Set, Queue, Map and views",
    "The collections framework provides interfaces and implementations for common data relationships.",
    "Choose structures by ordering, uniqueness, lookup and mutation requirements.",
    """import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> scores = new HashMap<>();
        scores.put("Ada", 95);
        System.out.println(scores.get("Ada"));
    }
}""",
)
java(
    "Collections and Generics", "generics", "Generics, bounds, wildcards and type erasure",
    "Generics move checks to compile time; erasure means runtime type information is limited.",
    "Build type-safe reusable APIs.",
    """import java.util.*;

public class Main {
    static double sum(List<? extends Number> values) {
        return values.stream().mapToDouble(Number::doubleValue).sum();
    }
    public static void main(String[] args) {
        System.out.println(sum(List.of(2, 3.5)));
    }
}""",
)
java(
    "Collections and Generics", "streams", "Streams, collectors and aggregate pipelines",
    "Streams express lazy transformation and terminal aggregation without mutating the source.",
    "Filter, map, group and summarize collections.",
    """import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        Map<Integer, List<String>> byLength =
            Stream.of("Java", "Python", "Go").collect(Collectors.groupingBy(String::length));
        System.out.println(byLength);
    }
}""",
    introduced="Java 8",
)
java(
    "Collections and Generics", "optional", "Optional and absence",
    "Optional models an absent return value without encoding it as a nullable convention.",
    "Make return absence explicit in library APIs.",
    """import java.util.Optional;

public class Main {
    static Optional<Integer> parse(String value) {
        try { return Optional.of(Integer.parseInt(value)); }
        catch (NumberFormatException e) { return Optional.empty(); }
    }
    public static void main(String[] args) {
        System.out.println(parse("42").orElse(0));
    }
}""",
    introduced="Java 8",
)
java(
    "Collections and Generics", "iterators-comparators", "Iteration, Iterable and Comparator",
    "Iteration supports traversal; comparators define reusable sorting order.",
    "Traverse and rank domain objects.",
    """import java.util.*;

public class Main {
    record Person(String name, int age) {}
    public static void main(String[] args) {
        var people = List.of(new Person("Ada", 30), new Person("Lin", 25));
        people.stream().sorted(Comparator.comparingInt(Person::age))
            .forEach(System.out::println);
    }
}""",
)
java(
    "Errors, I/O and Resources", "exceptions", "Checked and unchecked exceptions",
    "Exceptions represent recoverable failures and programming errors through a typed propagation path.",
    "Handle operational failure with useful context and recovery.",
    """import java.nio.file.*;

public class Main {
    public static void main(String[] args) {
        try {
            Files.readString(Path.of("missing.txt"));
        } catch (java.io.IOException exception) {
            System.out.println("Read failed: " + exception.getClass().getSimpleName());
        }
    }
}""",
)
java(
    "Errors, I/O and Resources", "try-resources", "try-with-resources and AutoCloseable",
    "Automatic resource management closes files, streams, connections and other scoped resources.",
    "Prevent resource leaks and preserve suppressed exceptions.",
    """import java.nio.file.*;

public class Main {
    public static void main(String[] args) throws Exception {
        Path path = Files.createTempFile("academy", ".txt");
        try (var writer = Files.newBufferedWriter(path)) {
            writer.write("hello");
        }
        System.out.println(Files.size(path));
    }
}""",
    introduced="Java 7",
)
java(
    "Errors, I/O and Resources", "nio", "Paths, Files, NIO and buffers",
    "NIO separates channels, buffers and selectors for efficient file and network I/O.",
    "Process large files and implement scalable I/O.",
    """import java.nio.file.*;
import java.util.*;

public class Main {
    public static void main(String[] args) throws Exception {
        Path path = Files.createTempFile("lines", ".txt");
        Files.write(path, List.of("one", "two"));
        System.out.println(Files.readAllLines(path));
    }
}""",
)
java(
    "Errors, I/O and Resources", "serialization", "Serialization and data exchange",
    "Java serialization persists graphs, while JSON/protobuf/DTO formats usually offer safer integration contracts.",
    "Understand object encoding, compatibility and trust boundaries.",
    """import java.io.*;

public class Main {
    record Message(String text) implements Serializable {}
    public static void main(String[] args) {
        System.out.println(new Message("hello"));
    }
}""",
    cautions=("Do not deserialize untrusted binary Java object streams.",),
)
java(
    "Functional and Reactive Programming", "lambdas", "Lambdas and functional interfaces",
    "Lambdas implement a single abstract method and support composable behavior.",
    "Pass behavior to APIs for callbacks, transformations and policies.",
    """import java.util.function.Predicate;

public class Main {
    public static void main(String[] args) {
        Predicate<String> nonBlank = text -> !text.isBlank();
        System.out.println(nonBlank.test("Java"));
    }
}""",
    introduced="Java 8",
)
java(
    "Functional and Reactive Programming", "method-references", "Method references and composition",
    "Method references name an existing method as a functional interface implementation.",
    "Improve readability and compose transformations.",
    """import java.util.*;
import java.util.function.*;

public class Main {
    public static void main(String[] args) {
        Function<String, Integer> length = String::length;
        System.out.println(List.of("A", "BC").stream().map(length).toList());
    }
}""",
    introduced="Stream.toList requires Java 16",
)
java(
    "Functional and Reactive Programming", "completable-future", "CompletableFuture and asynchronous composition",
    "CompletableFuture represents asynchronous completion and supports chaining, combination and failure handlers.",
    "Compose non-blocking independent tasks.",
    """import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) {
        CompletableFuture<Integer> value = CompletableFuture
            .supplyAsync(() -> 21)
            .thenApply(number -> number * 2);
        System.out.println(value.join());
    }
}""",
    introduced="Java 8",
)
java(
    "Concurrency and Threads", "thread-basics", "Threads, Runnable and Callable",
    "A thread is an execution path; Runnable returns nothing and Callable returns a result or exception.",
    "Understand concurrency units and task lifecycle.",
    """public class Main {
    public static void main(String[] args) throws Exception {
        Thread thread = new Thread(() -> System.out.println("worker"));
        thread.start();
        thread.join();
    }
}""",
    level="intermediate",
    introduced="Java 1",
)
java(
    "Concurrency and Threads", "executors", "ExecutorService, pools and futures",
    "Executors decouple task submission from thread creation and lifecycle.",
    "Bound worker count, collect results and shut down cleanly.",
    """import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(2);
        try {
            Future<Integer> result = pool.submit(() -> 6 * 7);
            System.out.println(result.get());
        } finally { pool.shutdown(); }
    }
}""",
    level="intermediate",
    cautions=("Always shut down executors and define bounded queues/capacity.",),
)
java(
    "Concurrency and Threads", "synchronization", "Synchronization, locks and condition variables",
    "Mutual exclusion and conditions protect shared invariants while allowing coordinated waiting.",
    "Protect compound state and coordinate worker phases.",
    """public class Main {
    static int counter;
    public static void main(String[] args) throws Exception {
        Thread one = new Thread(() -> { synchronized (Main.class) { counter++; } });
        Thread two = new Thread(() -> { synchronized (Main.class) { counter++; } });
        one.start(); two.start(); one.join(); two.join();
        System.out.println(counter);
    }
}""",
    level="advanced",
    cautions=("Avoid holding locks across blocking external work.",),
)
java(
    "Concurrency and Threads", "atomics-memory-model", "Volatile, atomics and the Java memory model",
    "Visibility and ordering require happens-before relationships; atomics provide narrow atomic updates.",
    "Share state safely without unnecessary locking.",
    """import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        AtomicInteger count = new AtomicInteger();
        Thread one = new Thread(count::incrementAndGet);
        Thread two = new Thread(count::incrementAndGet);
        one.start(); two.start(); one.join(); two.join();
        System.out.println(count.get());
    }
}""",
    level="advanced",
)
java(
    "Concurrency and Threads", "concurrent-collections", "Concurrent collections and work coordination",
    "ConcurrentHashMap, BlockingQueue and synchronization tools provide specialized shared-state operations.",
    "Build producer-consumer and concurrent registry systems.",
    """import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) throws Exception {
        BlockingQueue<String> queue = new ArrayBlockingQueue<>(2);
        queue.put("job");
        System.out.println(queue.take());
    }
}""",
    level="advanced",
)
java(
    "Concurrency and Threads", "parallel-streams", "Parallel streams and fork/join",
    "Parallel streams divide suitable aggregate work across the common fork/join pool.",
    "Speed up CPU-heavy, associative operations when data and workload justify it.",
    """import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        long total = LongStream.rangeClosed(1, 10000).parallel().sum();
        System.out.println(total);
    }
}""",
    level="advanced",
    introduced="Java 8",
    cautions=("Avoid parallel shared-state side effects and blocking I/O.",),
)
java(
    "Concurrency and Threads", "virtual-threads", "Virtual threads and structured concurrency",
    "Virtual threads provide lightweight, blocking-style tasks; structured concurrency scopes related subtasks as one unit.",
    "Scale I/O-heavy workloads and manage concurrent task lifecycles.",
    """import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) throws Exception {
        try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
            var result = executor.submit(() -> "virtual worker");
            System.out.println(result.get());
        }
    }
}""",
    level="advanced",
    introduced="Java 21; structured concurrency is preview in some releases",
    cautions=("Use structured concurrency only after checking the exact JDK preview status.",),
)
java(
    "Networking and Web", "http-client", "HTTP Client and JSON boundaries",
    "The standard HTTP client supports synchronous and asynchronous requests with typed result bodies.",
    "Call APIs without a third-party client.",
    """import java.net.URI;
import java.net.http.*;
import java.time.Duration;

public class Main {
    public static void main(String[] args) {
        HttpClient client = HttpClient.newBuilder()
            .connectTimeout(Duration.ofSeconds(5)).build();
        System.out.println(client.version());
    }
}""",
    level="intermediate",
    introduced="Java 11",
)
java(
    "Modules and Packaging", "modules", "Java modules with module-info",
    "JPMS declares required modules, exports and services with strong encapsulation.",
    "Control dependencies and public package boundaries.",
    """import java.util.Objects;

public class Main {
    public static void main(String[] args) {
        System.out.println(Objects.nonNull(Main.class.getModule()));
    }
}""",
    level="advanced",
    introduced="Java 9",
)
java(
    "Modules and Packaging", "build-tools", "Maven, Gradle and dependency management",
    "Build tools provide reproducible compile, dependency, test, package and release lifecycle tasks.",
    "Standardize project structure and automation.",
    """public class Main {
    public static void main(String[] args) {
        System.out.println("Run with: mvn test or gradle test");
    }
}""",
    level="intermediate",
)
java(
    "Testing and Quality", "testing", "Unit tests, JUnit and test doubles",
    "Automated tests validate behavior, boundaries and regressions at small, deterministic scope.",
    "Protect important logic during change.",
    """public class Main {
    static int add(int a, int b) { return a + b; }
    public static void main(String[] args) {
        if (add(2, 3) != 5) throw new AssertionError("add failed");
        System.out.println("test passed");
    }
}""",
    level="intermediate",
)
java(
    "Testing and Quality", "logging-observability", "Logging, metrics and tracing",
    "Structured signals connect behavior, performance and incidents without exposing secrets.",
    "Diagnose production behavior and service dependencies.",
    """import java.util.logging.*;

public class Main {
    public static void main(String[] args) {
        Logger log = Logger.getLogger("academy");
        log.info("order.created orderId=42");
    }
}""",
    level="intermediate",
    cautions=("Never log passwords, tokens or unnecessary personal data.",),
)
java(
    "JVM, Performance and Security", "gc-memory", "JVM memory, GC and object lifetime",
    "The heap, stacks, metaspace and garbage collector determine allocation and reclamation behavior.",
    "Diagnose pressure, pause times and retention.",
    """public class Main {
    public static void main(String[] args) {
        Runtime runtime = Runtime.getRuntime();
        System.out.println("Heap max: " + runtime.maxMemory());
    }
}""",
    level="advanced",
)
java(
    "JVM, Performance and Security", "profiling", "JFR, JMC, profiling and benchmarking",
    "Java Flight Recorder and profilers expose allocations, CPU, locks and JVM events.",
    "Measure real bottlenecks before optimization.",
    """public class Main {
    public static void main(String[] args) {
        long start = System.nanoTime();
        long sum = 0;
        for (int i = 0; i < 100000; i++) sum += i;
        System.out.println(sum + " in " + (System.nanoTime() - start) + "ns");
    }
}""",
    level="advanced",
    cautions=("Microbenchmarks require JMH for reliable conclusions.",),
)
java(
    "JVM, Performance and Security", "java-security", "Secure coding, cryptography and input validation",
    "Validate external input, use maintained cryptography APIs, apply least privilege and protect secrets.",
    "Reduce injection, deserialization, traversal and data leakage risks.",
    """import java.nio.file.Path;

public class Main {
    static Path safeUserFile(Path root, String name) {
        if (name.contains("..")) throw new IllegalArgumentException("Invalid name");
        return root.resolve(name).normalize();
    }
    public static void main(String[] args) {
        System.out.println(safeUserFile(Path.of("uploads"), "avatar.png"));
    }
}""",
    level="advanced",
)

JAVA_VERSIONS = {
    "Java 8": (
        "Lambdas, streams, method references, default methods, Optional, Date/Time API, Nashorn baseline."
    ),
    "Java 9": (
        "JPMS modules, JShell, collection factories, private interface methods and improved process APIs."
    ),
    "Java 10": (
        "Local-variable var for initialized local variables, G1 improvements and application class-data sharing."
    ),
    "Java 11": (
        "Standard HttpClient, String helpers, single-file source launch and the first LTS after Java 8."
    ),
    "Java 12": (
        "Switch expressions preview, Shenandoah experimental GC and performance work."
    ),
    "Java 13": (
        "Text blocks preview, switch preview refinement and dynamic CDS archive."
    ),
    "Java 14": (
        "Standard switch expressions, records preview, pattern matching instanceof preview and helpful NPEs."
    ),
    "Java 15": (
        "Standard text blocks, sealed classes preview and hidden classes."
    ),
    "Java 16": (
        "Standard records and pattern matching for instanceof, Stream.toList, jpackage and strong JDK internals."
    ),
    "Java 17": (
        "Sealed classes, pattern matching for switch preview, enhanced random generators and an LTS release."
    ),
    "Java 18": (
        "UTF-8 by default, simple web server, code snippets in Javadoc and platform updates."
    ),
    "Java 19": (
        "Virtual threads preview, structured concurrency preview, pattern matching for switch preview."
    ),
    "Java 20": (
        "Second previews for record patterns, pattern matching for switch and structured/virtual-thread evolution."
    ),
    "Java 21": (
        "LTS: virtual threads, sequenced collections, pattern matching for switch, record patterns, generation ZGC."
    ),
    "Java 22": (
        "Unnamed variables/patterns, foreign function and memory evolution, region pinning for G1 and launch multi-file sources."
    ),
    "Java 23": (
        "Further preview evolution for primitive patterns, structured concurrency and class-file APIs; ZGC generational default."
    ),
    "Java 24": (
        "Stream gatherers, class-file API, structured concurrency preview updates and post-quantum cryptography work."
    ),
    "Java 25": (
        "LTS release: scoped values, compact source files/instance main methods, flexible constructor bodies, "
        "module import declarations, KDF API, compact object headers, JFR enhancements and AOT ergonomics."
    ),
    "Java 26": (
        "HTTP/3 for HttpClient, ahead-of-time object caching, G1 throughput work, applet API removal, "
        "and continued previews for structured concurrency, lazy constants, primitive patterns and PEM support."
    ),
    "Java 27": (
        "G1 as the default GC in all environments, compact object headers by default, post-quantum TLS key "
        "exchange, JFR in-process redaction and continued preview/incubator evolution."
    ),
}

for version, description in JAVA_VERSIONS.items():
    version_id = version.lower().replace(" ", "-")
    java(
        "Version Timeline", f"version-{version_id}", version,
        description,
        f"Learn the shipped themes and migration relevance of {version}.",
        """public class Main {
    public static void main(String[] args) {
        System.out.printf("Running %s; review the selected release note in the academy.%n",
            System.getProperty("java.version"));
    }
}""",
        level="version guide",
        introduced=version,
        uses=("Planning runtime upgrades", "Checking language/API availability"),
        cautions=("Preview and incubator features require exact-JDK flags and should not be assumed stable.",),
    )


python(
    "Language and Runtime Basics", "python-platform", "Python, CPython and the interpreter",
    "Python source is parsed into bytecode and commonly executed by CPython, with alternative runtimes for other needs.",
    "Understand modules, imports, bytecode, the runtime and the standard library.",
    """import platform
import sys

print(sys.version)
print(platform.python_implementation())""",
)
python(
    "Language and Runtime Basics", "syntax-variables", "Syntax, indentation, variables and assignment",
    "Indentation defines suites; names bind to objects and assignment creates bindings rather than variable boxes.",
    "Read and write idiomatic Python structure.",
    """name = "Ada"
score = 95
active = True
print(name, score, active)""",
)
python(
    "Language and Runtime Basics", "numeric-types", "Numbers, booleans and numeric operations",
    "Python has integers, floating point, complex numbers and booleans with rich arithmetic semantics.",
    "Perform reliable numeric operations and conversions.",
    """from decimal import Decimal

print(7 // 2, 7 % 2, 2 ** 8)
print(Decimal("0.10") + Decimal("0.20"))""",
    cautions=("Use Decimal/Fraction when exact decimal/rational behavior matters.",),
)
python(
    "Language and Runtime Basics", "strings", "Strings, f-strings, bytes and encoding",
    "Text is Unicode; bytes are encoded data, and f-strings provide embedded expression formatting.",
    "Process text without lossy or accidental Unicode conversions.",
    """message = "Café"
encoded = message.encode("utf-8")
print(f"{message.upper()} -> {encoded}")""",
)
python(
    "Language and Runtime Basics", "control-flow", "Conditions, loops, match and control flow",
    "if/elif/else, for, while, break, continue and structural pattern matching direct execution.",
    "Implement decisions and repeated work clearly.",
    """values = [1, 2, 3, 4]
for value in values:
    match value % 2:
        case 0: print(f"{value} is even")
        case _: print(f"{value} is odd")""",
    introduced="match requires Python 3.10",
)
python(
    "Language and Runtime Basics", "functions", "Functions, arguments and return values",
    "Functions accept positional, keyword, variadic and keyword-only parameters and can return multiple values.",
    "Package reusable behavior behind clear contracts.",
    """def divide(total: float, count: int, *, precision: int = 2) -> float:
    return round(total / count, precision)

print(divide(10, 3, precision=3))""",
)
python(
    "Language and Runtime Basics", "scope", "LEGB scope, closures and nonlocal",
    "Name resolution follows local, enclosing, global and built-in scope.",
    "Retain state and avoid accidental variable shadowing.",
    """def counter(start: int = 0):
    value = start
    def increment():
        nonlocal value
        value += 1
        return value
    return increment

next_value = counter()
print(next_value(), next_value())""",
)
python(
    "Data Structures", "lists-tuples", "Lists, tuples and sequences",
    "Lists are mutable sequences; tuples are immutable sequences often used for fixed records.",
    "Choose mutation and unpacking behavior intentionally.",
    """items = [3, 1, 2]
items.sort()
point = (items[0], items[-1])
print(point)""",
)
python(
    "Data Structures", "dicts-sets", "Dictionaries, sets and mappings",
    "Dictionaries map hashable keys to values; sets represent unique hashable members.",
    "Build indexes, groups and membership tests.",
    """scores = {"Ada": 95, "Lin": 88}
scores["Sam"] = 91
print(scores.get("Ada"), set(scores))""",
)
python(
    "Data Structures", "comprehensions", "Comprehensions and generator expressions",
    "Comprehensions transform collections; generator expressions stream one result at a time.",
    "Express filtering/mapping efficiently and readably.",
    """squares = [number * number for number in range(6) if number % 2]
total = sum(number for number in squares)
print(squares, total)""",
)
python(
    "Data Structures", "collections", "collections and data-structure choices",
    "deque, defaultdict, Counter, namedtuple and other collection utilities address specialized needs.",
    "Choose structures by access, ordering and missing-key behavior.",
    """from collections import Counter, deque

queue = deque(["first", "second"])
queue.append("third")
print(queue.popleft())
print(Counter("banana"))""",
)
python(
    "Functions and Object-Oriented Python", "decorators", "Decorators and higher-order functions",
    "Decorators accept and return callable behavior while higher-order functions consume or produce functions.",
    "Add cross-cutting behavior without duplicating wrappers.",
    """def traced(function):
    def wrapper(*args, **kwargs):
        print("calling", function.__name__)
        return function(*args, **kwargs)
    return wrapper

@traced
def total(a, b):
    return a + b

print(total(2, 3))""",
    level="intermediate",
)
python(
    "Functions and Object-Oriented Python", "classes", "Classes, instances and special methods",
    "Python classes hold behavior; special methods integrate objects with language protocols.",
    "Model stateful objects and domain behavior.",
    """class Account:
    def __init__(self, account_id: str):
        self.account_id = account_id
    def __repr__(self) -> str:
        return f"Account({self.account_id!r})"

print(Account("A-1"))""",
)
python(
    "Functions and Object-Oriented Python", "dataclasses", "Dataclasses and attrs-style records",
    "Dataclasses generate common initialization and value-object methods from annotations.",
    "Create concise validated or immutable data carriers.",
    """from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int

print(Point(2, 3))""",
    introduced="Python 3.7",
)
python(
    "Functions and Object-Oriented Python", "inheritance", "Inheritance, composition and MRO",
    "Python supports multiple inheritance; the MRO determines cooperative method lookup.",
    "Prefer composition unless subtype behavior is genuinely required.",
    """class Named:
    def label(self):
        return self.name.upper()

class User(Named):
    def __init__(self, name: str):
        self.name = name

print(User("Ada").label())""",
)
python(
    "Functions and Object-Oriented Python", "abstract-protocols", "Abstract classes and structural protocols",
    "ABC inheritance enforces nominal contracts, while Protocol supports structural typing.",
    "Define capabilities for runtime or static checking.",
    """from typing import Protocol

class Writer(Protocol):
    def write(self, message: str) -> int: ...

def emit(target: Writer) -> None:
    target.write("hello")

emit(__import__("sys").stdout)""",
    level="advanced",
    introduced="Protocol in Python 3.8",
)
python(
    "Functions and Object-Oriented Python", "properties", "Properties, descriptors and metaclasses",
    "Descriptors intercept attribute behavior; metaclasses can customize class creation.",
    "Control API compatibility, validation and frameworks.",
    """class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    @property
    def celsius(self):
        return self._celsius
    @celsius.setter
    def celsius(self, value):
        if value < -273.15: raise ValueError("Below absolute zero")
        self._celsius = value

temperature = Temperature(20)
print(temperature.celsius)""",
    level="advanced",
)
python(
    "Iterators, Generators and Context", "iterators", "Iteration protocol and custom iterators",
    "Objects implement __iter__ and __next__ to participate in for loops and lazy consumers.",
    "Create reusable streaming interfaces.",
    """class Count:
    def __init__(self, stop: int):
        self.current, self.stop = 0, stop
    def __iter__(self):
        return self
    def __next__(self):
        if self.current >= self.stop: raise StopIteration
        value = self.current
        self.current += 1
        return value

print(list(Count(4)))""",
    level="intermediate",
)
python(
    "Iterators, Generators and Context", "generators", "Generators, yield and yield from",
    "Generators suspend execution and stream values without materializing a complete collection.",
    "Process large data and composable pipelines.",
    """def even_numbers(limit: int):
    for number in range(limit):
        if number % 2 == 0:
            yield number

print(list(even_numbers(10)))""",
    level="intermediate",
)
python(
    "Iterators, Generators and Context", "context-managers", "Context managers and ExitStack",
    "Context managers acquire and release resources around with blocks, including multiple dynamic resources.",
    "Guarantee deterministic cleanup.",
    """from contextlib import contextmanager

@contextmanager
def labeled(name: str):
    print("enter", name)
    try: yield name
    finally: print("exit", name)

with labeled("db"):
    print("work")""",
)
python(
    "Errors, I/O and Serialization", "exceptions", "Exceptions, chaining and custom errors",
    "Exceptions communicate failure; chaining preserves the original cause when translating boundaries.",
    "Handle recoverable failures with context.",
    """class UserNotFound(Exception): pass

def find_user(user_id: str):
    if user_id != "u-1": raise UserNotFound(user_id)
    return {"id": user_id}

try: find_user("u-2")
except UserNotFound as error: print("missing:", error)""",
)
python(
    "Errors, I/O and Serialization", "files", "Paths, text, binary and filesystem operations",
    "pathlib and file objects provide safe portable file and stream operations.",
    "Read, write and transform files.",
    """from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "note.txt"
    path.write_text("hello", encoding="utf-8")
    print(path.read_text(encoding="utf-8"))""",
)
python(
    "Errors, I/O and Serialization", "json-csv", "JSON, CSV and serialization boundaries",
    "Serialization converts Python values into interchange formats; schema and validation remain application concerns.",
    "Exchange data with files, APIs and jobs.",
    """import json

record = {"id": 1, "active": True}
payload = json.dumps(record)
print(json.loads(payload))""",
)
python(
    "Errors, I/O and Serialization", "pickle-security", "Pickle, trust boundaries and safe formats",
    "Pickle reconstructs Python objects and must not process untrusted input.",
    "Persist compatible private Python objects only when the trust boundary is controlled.",
    """import json

payload = json.dumps({"status": "safe"})
print(json.loads(payload))""",
    level="advanced",
    cautions=("Never unpickle data from untrusted or unauthenticated sources.",),
)
python(
    "Typing and Validation", "type-hints", "Type hints, generics and union types",
    "Annotations describe types for tools and readers while normal Python execution remains dynamic.",
    "Improve editor support, APIs and static analysis.",
    """def first(items: list[str]) -> str | None:
    return items[0] if items else None

print(first(["Ada"]))""",
    level="intermediate",
    introduced="PEP 604 unions require Python 3.10",
)
python(
    "Typing and Validation", "typing-tools", "TypedDict, Protocol, TypeVar and type checkers",
    "Static type constructs model structured records, generic relationships and protocols.",
    "Catch boundary and refactor mistakes before runtime.",
    """from typing import TypeVar

T = TypeVar("T")

def first(items: list[T]) -> T:
    return items[0]

print(first([10, 20]))""",
    level="advanced",
)
python(
    "Typing and Validation", "validation", "Runtime validation and data contracts",
    "Python types alone are not runtime validation; boundary parsing enforces shape and value constraints.",
    "Validate JSON, config and user input.",
    """def create_user(payload: dict[str, object]) -> str:
    name = payload.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must be a non-empty string")
    return name.strip()

print(create_user({"name": "Ada"}))""",
    level="intermediate",
)
python(
    "Concurrency and Parallelism", "threads", "Threads, locks and shared memory",
    "Threads run concurrently in one process and coordinate access to shared mutable state.",
    "Handle I/O concurrent work and bound synchronization.",
    """from threading import Lock, Thread

count = 0
lock = Lock()
def increment():
    global count
    with lock: count += 1

workers = [Thread(target=increment) for _ in range(2)]
[worker.start() for worker in workers]
[worker.join() for worker in workers]
print(count)""",
    level="advanced",
    cautions=("CPython threads are not a general solution for CPU-bound speedup.",),
)
python(
    "Concurrency and Parallelism", "thread-pools", "ThreadPoolExecutor and futures",
    "Thread pools reuse workers and expose future results, cancellation and completion.",
    "Run bounded I/O operations concurrently.",
    """from concurrent.futures import ThreadPoolExecutor
import time

def work(value: int) -> int:
    time.sleep(0.01)
    return value * value

with ThreadPoolExecutor(max_workers=2) as pool:
    print(list(pool.map(work, [1, 2, 3, 4])))""",
    level="advanced",
)
python(
    "Concurrency and Parallelism", "processes", "ProcessPoolExecutor and multiprocessing",
    "Processes isolate memory and can run CPU-bound tasks on multiple cores.",
    "Parallelize compute while designing serialization and process startup costs.",
    """if __name__ == "__main__":
    import os
    print("process", os.getpid())""",
    level="advanced",
    cautions=("Protect the entry point for spawned-process platforms.",),
)
python(
    "Concurrency and Parallelism", "asyncio", "Asyncio, coroutines and event loops",
    "async/await schedules cooperative I/O work on an event loop.",
    "Build concurrent network, messaging and timer workloads.",
    """import asyncio

async def work(name: str) -> str:
    await asyncio.sleep(0.01)
    return f"{name} complete"

async def main():
    print(await asyncio.gather(work("one"), work("two")))

asyncio.run(main())""",
    level="advanced",
)
python(
    "Concurrency and Parallelism", "async-cancellation", "Cancellation, timeouts and task groups",
    "Task groups keep structured concurrent lifecycles and propagate failure safely.",
    "Coordinate related asynchronous work with bounded time.",
    """import asyncio

async def main():
    async with asyncio.TaskGroup() as group:
        first = group.create_task(asyncio.sleep(0.01, result=1))
        second = group.create_task(asyncio.sleep(0.02, result=2))
    print(first.result(), second.result())

asyncio.run(main())""",
    level="advanced",
    introduced="Python 3.11",
)
python(
    "Concurrency and Parallelism", "gil-free-threading", "GIL, free-threaded CPython and memory visibility",
    "The traditional CPython GIL serializes Python bytecode; optional free-threaded builds change CPU-scaling and extension expectations.",
    "Understand concurrency behavior, library support and deployment risk.",
    """import sys
import sysconfig

print(sys.implementation)
print(sysconfig.get_config_var("Py_GIL_DISABLED"))""",
    level="advanced",
    introduced="Experimental/free-threaded builds in Python 3.13",
    cautions=("A free-threaded build requires ABI-compatible dependencies and stronger concurrency testing.",),
)
python(
    "Modules, Packages and Environments", "imports", "Imports, modules and packages",
    "Python resolves modules through search paths and package initializers.",
    "Organize reusable code and avoid import side effects.",
    """from pathlib import Path

print(Path(__file__).name if "__file__" in globals() else "interactive")""",
)
python(
    "Modules, Packages and Environments", "environments", "venv, pip, lock files and packaging",
    "Isolated environments and reproducible metadata separate projects and pin dependencies.",
    "Develop, test and ship repeatable applications.",
    """import sys

print(sys.prefix)
print("Use pyproject.toml plus a lock/build tool for repeatable installs.")""",
    level="intermediate",
)
python(
    "Web, Data and Integration", "http", "HTTP clients, servers and JSON APIs",
    "The standard library can create basic HTTP interactions; production services add validation and operational controls.",
    "Understand requests, responses, status codes and timeouts.",
    """from urllib.request import Request

request = Request("https://example.com", headers={"Accept": "text/html"})
print(request.get_method(), request.full_url)""",
    level="intermediate",
    cautions=("Always set network timeouts and validate remote data.",),
)
python(
    "Testing and Quality", "unittest", "Unit tests, pytest concepts and test isolation",
    "Automated tests verify small behavior with clear setup, assertions and deterministic outcomes.",
    "Protect changes and isolate external systems.",
    """import unittest

class ExampleTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(4, 2 + 2)

if __name__ == "__main__":
    unittest.main()""",
)
python(
    "Testing and Quality", "logging", "Logging, metrics and tracing",
    "Structured operational signals support debugging, alerting and audit without leaking sensitive data.",
    "Observe runtime behavior safely.",
    """import logging

logging.basicConfig(level=logging.INFO)
logging.info("order.created order_id=%s", "42")""",
)
python(
    "Performance, Memory and Security", "profiling", "Profiling, benchmarking and optimization",
    "Measurement identifies CPU, allocation, I/O and algorithmic bottlenecks before changing code.",
    "Optimize based on evidence.",
    """import cProfile
import io
import pstats

stream = io.StringIO()
profiler = cProfile.Profile()
profiler.enable()
sum(range(10000))
profiler.disable()
print("profiling complete")""",
    level="advanced",
)
python(
    "Performance, Memory and Security", "memory", "References, garbage collection and weak references",
    "Reference counting and cyclic GC reclaim objects; retention, caches and cycles can still cause leaks.",
    "Understand object lifetime and controlled caching.",
    """import gc
import weakref

class Item: pass
item = Item()
reference = weakref.ref(item)
print(reference() is item)
del item
gc.collect()
print(reference())""",
    level="advanced",
)
python(
    "Performance, Memory and Security", "security", "Secure coding, secrets and input handling",
    "Security requires validated boundaries, safe deserialization, secret protection and least privilege.",
    "Reduce injection, path traversal and credential leakage.",
    """from pathlib import Path

def safe_file(root: Path, name: str) -> Path:
    if ".." in Path(name).parts: raise ValueError("invalid path")
    return (root / name).resolve()

print(safe_file(Path("uploads"), "avatar.png"))""",
    level="advanced",
    cautions=("Never log or hardcode secrets; do not trust framework input by default.",),
)

PYTHON_VERSIONS = {
    "Python 3.8": "Assignment expressions, positional-only parameters, f-string debugging, typing improvements.",
    "Python 3.9": "Built-in generic syntax, dictionary merge operators, relaxed decorators and string methods.",
    "Python 3.10": "Structural pattern matching, union type syntax, better errors and parameter specification.",
    "Python 3.11": "Faster CPython specialization, exception groups, TaskGroup, tomllib and richer tracebacks.",
    "Python 3.12": "Flexible f-string grammar, type parameter syntax, improved comprehensions and monitor instrumentation.",
    "Python 3.13": "Experimental free-threaded mode, JIT foundations, REPL improvements and standard-library evolution.",
    "Python 3.14": (
        "Template string literals, deferred annotation evaluation, standard-library subinterpreters, "
        "asyncio introspection, Zstandard compression and officially supported free-threaded mode."
    ),
    "Python 3.15": (
        "Explicit lazy imports, frozendict and sentinel builtins, UTF-8 as default encoding, unpacking "
        "in comprehensions, profiling package, upgraded JIT and stable ABI for free-threaded builds."
    ),
}

for version, description in PYTHON_VERSIONS.items():
    version_id = version.lower().replace(" ", "-").replace(".", "-")
    python(
        "Version Timeline", f"version-{version_id}", version,
        description,
        f"Learn the major language and runtime themes of {version}.",
        """import sys

print("Running on", sys.version.split()[0])
print("Use the release note in the academy to compare availability.")""",
        level="version guide",
        introduced=version,
        uses=("Planning runtime upgrades", "Checking syntax and standard-library availability"),
        cautions=("Feature support is runtime-specific; verify third-party package compatibility.",),
    )


class LearningCatalog:
    def __init__(self) -> None:
        self.all_topics = [*JAVA, *PYTHON]
        self.by_language = {
            "java": {item.id: item for item in JAVA},
            "python": {item.id: item for item in PYTHON},
        }
        if len({(item.language, item.id) for item in self.all_topics}) != len(self.all_topics):
            raise ValueError("Topic IDs must be unique per language.")

    def groups(self, language: str) -> list[str]:
        groups: list[str] = []
        for item in self.by_language[language].values():
            if item.group not in groups:
                groups.append(item.group)
        return groups

    def topics(self, language: str, group: str | None = None) -> list[Topic]:
        values = list(self.by_language[language].values())
        return values if group is None else [item for item in values if item.group == group]

    def get(self, language: str, identifier: str) -> Topic:
        return self.by_language[language][identifier]

    def search(self, query: str, language: str | None = None) -> list[Topic]:
        needle = query.casefold()
        languages = [language] if language else ["java", "python"]
        return [
            item
            for name in languages
            for item in self.topics(name)
            if needle in " ".join(
                (item.title, item.group, item.summary, item.purpose, item.introduced)
            ).casefold()
        ]
