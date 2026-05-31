import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
INTENTS_PATH = os.path.join(SCRIPT_DIR, 'intents.json')


def load_intents():
    try:
        with open(INTENTS_PATH, 'r', encoding='utf-8') as f:
            content = f.read()
        # Fix extra data issue by taking first valid JSON object
        first_brace = content.find('[')
        last_brace = content.rfind(']') + 1
        fixed_content = content[first_brace:last_brace]
        return json.loads(fixed_content)
    except Exception as e:
        print(f"JSON load error: {e}")
        print("Using fallback intents_ml_fixed.json")
        with open(os.path.join(SCRIPT_DIR, 'intents_ml_fixed.json'), 'r', encoding='utf-8') as f:
            return json.load(f)


def save_intents(intents):
    with open(INTENTS_PATH, 'w', encoding='utf-8') as f:
        json.dump(intents, f, ensure_ascii=False, indent=2)


def add_intent(intents, tag, en_p, hi_p, kn_p, en_r, hi_r, kn_r):
    if any(intent.get('tag') == tag for intent in intents):
        print(f'Skipping existing tag: {tag}')
        return False

    intents.append({
        'tag': tag,
        'patterns': {'en': en_p, 'hi': hi_p, 'kn': kn_p},
        'responses': {'en': en_r, 'hi': hi_r, 'kn': kn_r}
    })
    return True


def get_lab_intents():
    return [
        (
            'problem_solving_lab',
            [
                'Problem Solving Lab practical',
                'Problem Solving Lab viva',
                'C lab program',
                'Problem solving lab experiment',
                'Flowchart program',
                'Algorithm design lab',
                'Debugging lab question',
                'C programming lab'
            ],
            [
                'Problem Solving Lab practical kya hai',
                'Problem Solving Lab viva question',
                'C program likho',
                'C lab program kya hai',
                'Problem solving lab experiment',
                'Flowchart kaise banate hain',
                'Algorithm design lab',
                'Debugging lab question'
            ],
            [
                'Problem Solving Lab practical enu',
                'Problem Solving Lab viva prashne',
                'C program baradu',
                'C lab program enu',
                'Problem solving lab experiment',
                'Flowchart hege madodu',
                'Algorithm design lab',
                'Debugging lab prashne'
            ],
            [
                'Problem Solving Lab: Programs include factorial, Fibonacci, prime check, palindrome, Armstrong number, sum of digits, GCD/LCM. Viva: What is an algorithm? Compiler vs interpreter? Syntax vs logical errors? Time complexity?',
                'Debugging tips: Check semicolons, braces matching, variable initialization, loop conditions. Trace with printf. Common errors: segmentation fault, infinite loops, uninitialized variables, off-by-one errors.'
            ],
            [
                'Problem Solving Lab: Programs mein factorial, Fibonacci, prime check, palindrome, Armstrong number, sum of digits, GCD/LCM hain. Viva: Algorithm kya hai? Compiler vs interpreter? Syntax vs logical errors? Time complexity?',
                'Debugging tips: Semicolons check karein, braces matching, variable initialization, loop conditions. Printf se trace karein. Common errors: segmentation fault, infinite loops, uninitialized variables, off-by-one errors.'
            ],
            [
                'Problem Solving Lab: Programs nalli factorial, Fibonacci, prime check, palindrome, Armstrong number, sum of digits, GCD/LCM idde. Viva: Algorithm enu? Compiler vs interpreter? Syntax vs logical errors? Time complexity?',
                'Debugging tips: Semicolons check madu, braces matching, variable initialization, loop conditions. Printf inda trace madu. Common errors: segmentation fault, infinite loops, uninitialized variables, off-by-one errors.'
            ]
        ),
        (
            'data_structure_lab',
            [
                'Data Structure Lab practical',
                'Data Structure Lab viva',
                'Write a program for array',
                'Linked list program',
                'Stack implementation',
                'Queue program',
                'Tree traversal program',
                'Graph program',
                'DS lab experiment'
            ],
            [
                'Data Structure Lab practical kya hai',
                'Data Structure Lab viva question',
                'Array ka program likho',
                'Linked list program',
                'Stack implementation',
                'Queue program',
                'Tree traversal program',
                'Graph program',
                'Data Structure Lab assignment'
            ],
            [
                'Data Structure Lab practical enu',
                'Data Structure Lab viva prashne',
                'Array program baradu',
                'Linked list program',
                'Stack implementation',
                'Queue program',
                'Tree traversal program',
                'Graph program',
                'Data Structure Lab assignment'
            ],
            [
                'DS Lab Programs: Array insertion/deletion/search. Linked List: singly - create, insert, delete, display. Stack using array/linked list - push, pop, peek, isEmpty. Queue - enqueue, dequeue using circular array.',
                'Tree Programs: Binary tree creation, inorder, preorder, postorder traversals. BST insertion, deletion, search. Graph Programs: Adjacency matrix/list, DFS, BFS. Viva: Array vs linked list? Stack vs Queue? BST vs BT?'
            ],
            [
                'DS Lab Programs: Array insertion/deletion/search. Linked List: singly - create, insert, delete, display. Stack using array/linked list - push, pop, peek, isEmpty. Queue - enqueue, dequeue using circular array.',
                'Tree Programs: Binary tree creation, inorder, preorder, postorder traversals. BST insertion, deletion, search. Graph Programs: Adjacency matrix/list, DFS, BFS. Viva: Array vs linked list? Stack vs Queue? BST vs BT?'
            ],
            [
                'DS Lab Programs: Array insertion/deletion/search. Linked List: singly - create, insert, delete, display. Stack using array/linked list - push, pop, peek, isEmpty. Queue - enqueue, dequeue using circular array.',
                'Tree Programs: Binary tree creation, inorder, preorder, postorder traversals. BST insertion, deletion, search. Graph Programs: Adjacency matrix/list, DFS, BFS. Viva: Array vs linked list? Stack vs Queue? BST vs BT?'
            ]
        ),
        (
            'java_lab',
            [
                'Java Lab practical',
                'Java Lab viva',
                'Write a Java program',
                'Java OOP program',
                'Java applet program',
                'Java exception handling program',
                'Java thread program',
                'Java file handling program',
                'Java lab experiment'
            ],
            [
                'Java Lab practical kya hai',
                'Java Lab viva question',
                'Java program likho',
                'Java OOP program',
                'Java applet program',
                'Java exception handling program',
                'Java thread program',
                'Java file handling program',
                'Java Lab assignment'
            ],
            [
                'Java Lab practical enu',
                'Java Lab viva prashne',
                'Java program baradu',
                'Java OOP program',
                'Java applet program',
                'Java exception handling program',
                'Java thread program',
                'Java file handling program',
                'Java Lab assignment'
            ],
            [
                'Java Lab Programs: Class & object with constructors, inheritance, method overloading/overriding, abstract class, interface, package. Applet: Draw shapes, handle mouse events. Exception Handling: Try-catch-finally, custom exceptions. Threading: Thread class, Runnable, synchronization.',
                'Viva: JVM vs JRE vs JDK? Constructor overloading? Final vs finally vs finalize? String vs StringBuffer? Garbage collection?'
            ],
            [
                'Java Lab Programs: Class & object with constructors, inheritance, method overloading/overriding, abstract class, interface, package. Applet: Shapes draw karein, mouse events handle. Exception Handling: Try-catch-finally, custom exceptions. Threading: Thread class, Runnable, synchronization.',
                'Viva: JVM vs JRE vs JDK? Constructor overloading? Final vs finally vs finalize? String vs StringBuffer? Garbage collection?'
            ],
            [
                'Java Lab Programs: Class & object with constructors, inheritance, method overloading/overriding, abstract class, interface, package. Applet: Shapes draw, mouse events handle. Exception Handling: Try-catch-finally, custom exceptions. Threading: Thread class, Runnable, synchronization.',
                'Viva: JVM vs JRE vs JDK? Constructor overloading? Final vs finally vs finalize? String vs StringBuffer? Garbage collection?'
            ]
        ),
        (
            'dbms_lab',
            [
                'DBMS Lab practical',
                'DBMS Lab viva',
                'Write a SQL query',
                'SQL lab program',
                'PL SQL program',
                'DBMS Lab experiment',
                'Normalization lab',
                'ER diagram lab',
                'Database lab practical'
            ],
            [
                'DBMS Lab practical kya hai',
                'DBMS Lab viva question',
                'SQL query likho',
                'SQL lab program',
                'PL SQL program',
                'DBMS Lab experiment',
                'Normalization lab',
                'ER diagram lab',
                'DBMS Lab assignment'
            ],
            [
                'DBMS Lab practical enu',
                'DBMS Lab viva prashne',
                'SQL query baradu',
                'SQL lab program',
                'PL SQL program',
                'DBMS Lab experiment',
                'Normalization lab',
                'ER diagram lab',
                'DBMS Lab assignment'
            ],
            [
                "DBMS Lab SQL: CREATE TABLE emp(emp_id INT PRIMARY KEY, name VARCHAR(50), salary DECIMAL(10,2), dept_id INT); INSERT INTO emp VALUES(1,'John',50000,10); SELECT * FROM emp WHERE salary > 40000;",
                'Joins: SELECT e.name, d.dept_name FROM emp e INNER JOIN dept d ON e.dept_id = d.dept_id; Aggregate: SELECT dept_id, AVG(salary) FROM emp GROUP BY dept_id HAVING COUNT(*) > 2;',
                'PL/SQL: CREATE OR REPLACE PROCEDURE get_bonus(p_id IN INT, bonus OUT DECIMAL) IS BEGIN SELECT salary*0.1 INTO bonus FROM emp WHERE emp_id = p_id; END;',
                'Normalization: 1NF - atomic values, 2NF - no partial dependency, 3NF - no transitive dependency. ER diagrams: Entities (rectangle), Attributes (ellipse), Relationships (diamond).',
                'Viva: Primary key vs Foreign key? WHERE vs HAVING? Types of joins? What is a trigger? ACID properties?'
            ],
            [
                "DBMS Lab SQL: CREATE TABLE emp(emp_id INT PRIMARY KEY, name VARCHAR(50), salary DECIMAL(10,2), dept_id INT); INSERT INTO emp VALUES(1,'John',50000,10); SELECT * FROM emp WHERE salary > 40000;",
                'Joins: SELECT e.name, d.dept_name FROM emp e INNER JOIN dept d ON e.dept_id = d.dept_id; Aggregate: SELECT dept_id, AVG(salary) FROM emp GROUP BY dept_id HAVING COUNT(*) > 2;',
                'PL/SQL: CREATE OR REPLACE PROCEDURE get_bonus(p_id IN INT, bonus OUT DECIMAL) IS BEGIN SELECT salary*0.1 INTO bonus FROM emp WHERE emp_id = p_id; END;',
                'Normalization: 1NF - atomic values, 2NF - no partial dependency, 3NF - no transitive dependency. ER diagrams: Entities (rectangle), Attributes (ellipse), Relationships (diamond).',
                'Viva: Primary key vs Foreign key? WHERE vs HAVING? Joins ke types? Trigger kya hai? ACID properties?'
            ],
            [
                "DBMS Lab SQL: CREATE TABLE emp(emp_id INT PRIMARY KEY, name VARCHAR(50), salary DECIMAL(10,2), dept_id INT); INSERT INTO emp VALUES(1,'John',50000,10); SELECT * FROM emp WHERE salary > 40000;",
                'Joins: SELECT e.name, d.dept_name FROM emp e INNER JOIN dept d ON e.dept_id = d.dept_id; Aggregate: SELECT dept_id, AVG(salary) FROM emp GROUP BY dept_id HAVING COUNT(*) > 2;',
                'PL/SQL: CREATE OR REPLACE PROCEDURE get_bonus(p_id IN INT, bonus OUT DECIMAL) IS BEGIN SELECT salary*0.1 INTO bonus FROM emp WHERE emp_id = p_id; END;',
                'Normalization: 1NF - atomic values, 2NF - no partial dependency, 3NF - no transitive dependency. ER diagrams: Entities (rectangle), Attributes (ellipse), Relationships (diamond).',
                'Viva: Primary key vs Foreign key? WHERE vs HAVING? Joins na taramgalu? Trigger enu? ACID properties?'
            ]
        ),
        (
            'computer_networks_lab',
            [
                'Computer Networks Lab practical',
                'Computer Networks Lab viva',
                'CN Lab program',
                'Socket programming lab',
                'Packet tracer lab',
                'Subnetting lab',
                'Network protocol lab',
                'CN Lab assignment'
            ],
            [
                'Computer Networks Lab practical kya hai',
                'Computer Networks Lab viva question',
                'Socket programming lab',
                'Packet tracer lab',
                'Subnetting lab',
                'Network protocol lab',
                'CN Lab assignment'
            ],
            [
                'Computer Networks Lab practical enu',
                'Computer Networks Lab viva prashne',
                'Socket programming lab',
                'Packet tracer lab',
                'Subnetting lab',
                'Network protocol lab',
                'CN Lab assignment'
            ],
            [
                'CN Lab: Socket programming (TCP/UDP), subnetting calculations, protocol analysis with Wireshark, Packet Tracer simulations.',
                'TCP Server: socket() -> bind() -> listen() -> accept() -> recv/send() -> close(). TCP Client: socket() -> connect() -> send/recv() -> close().',
                'Subnetting Example: 192.168.1.0/26 -> Subnet mask: 255.255.255.192, Networks: 192.168.1.0, 192.168.1.64, 192.168.1.128, 192.168.1.192. Hosts per subnet: 62.',
                'Packet Tracer: Design network with routers, switches, PCs. Configure static routing, DHCP, DNS, VLANs, NAT, ACLs.',
                'Viva: OSI 7 layers? TCP vs UDP? IP address classes? What is NAT? Router vs Switch? What is bandwidth?'
            ],
            [
                'CN Lab: Socket programming (TCP/UDP), subnetting calculations, protocol analysis with Wireshark, Packet Tracer simulations.',
                'TCP Server: socket() -> bind() -> listen() -> accept() -> recv/send() -> close(). TCP Client: socket() -> connect() -> send/recv() -> close().',
                'Subnetting Example: 192.168.1.0/26 -> Subnet mask: 255.255.255.192, Networks: 192.168.1.0, 192.168.1.64, 192.168.1.128, 192.168.1.192. Hosts per subnet: 62.',
                'Packet Tracer: Network design karein routers, switches, PCs ke saath. Static routing, DHCP, DNS, VLANs, NAT, ACLs configure karein.',
                'Viva: OSI 7 layers? TCP vs UDP? IP address classes? NAT kya hai? Router vs Switch? Bandwidth kya hai?'
            ],
            [
                'CN Lab: Socket programming (TCP/UDP), subnetting calculations, protocol analysis with Wireshark, Packet Tracer simulations.',
                'TCP Server: socket() -> bind() -> listen() -> accept() -> recv/send() -> close(). TCP Client: socket() -> connect() -> send/recv() -> close().',
                'Subnetting Example: 192.168.1.0/26 -> Subnet mask: 255.255.255.192, Networks: 192.168.1.0, 192.168.1.64, 192.168.1.128, 192.168.1.192. Hosts per subnet: 62.',
                'Packet Tracer: Network design madu routers, switches, PCs jothege. Static routing, DHCP, DNS, VLANs, NAT, ACLs configure.',
                'Viva: OSI 7 layers? TCP vs UDP? IP address classes? NAT enu? Router vs Switch? Bandwidth enu?'
            ]
        ),
        (
            'python_programming_lab',
            [
                'Python Programming Lab practical',
                'Python Lab viva',
                'Write a Python program',
                'Python NumPy program',
                'Python Pandas program',
                'Python file handling program',
                'Python GUI program',
                'Python lab experiment',
                'Python Lab assignment',
                'Python programming practical'
            ],
            [
                'Python Programming Lab practical kya hai',
                'Python Lab viva question',
                'Python program likho',
                'Python NumPy program',
                'Python Pandas program',
                'Python file handling program',
                'Python GUI program',
                'Python lab experiment',
                'Python Lab assignment',
                'Python practical'
            ],
            [
                'Python Programming Lab practical enu',
                'Python Lab viva prashne',
                'Python program baradu',
                'Python NumPy program',
                'Python Pandas program',
                'Python file handling program',
                'Python GUI program',
                'Python lab experiment',
                'Python Lab assignment',
                'Python practical'
            ],
            [
                'Python Lab: Basic programs - factorial, Fibonacci, prime check, palindrome, list/dict operations, file read/write. NumPy: Array creation, reshape, slice, matrix multiply, mean/std.',
                "Pandas: df = pd.read_csv('data.csv'); df.head(); df.describe(); df.groupby('col').sum(); df.dropna(); df.fillna(0); Data filtering and merging.",
                'Matplotlib: plt.plot(x,y); plt.bar(x,y); plt.hist(data); plt.scatter(x,y); plt.title(); plt.show(). Seaborn: sns.heatmap(corr); sns.pairplot(df); sns.boxplot(x,y,data=df).',
                'GUI (Tkinter): root = Tk(); Label(root,text=\'Hello\').pack(); Entry(root).pack(); Button(root,command=callback).pack(); mainloop().',
                'Viva: List vs Tuple vs Set? What is NumPy array? DataFrame vs Series? What is lambda? How to handle exceptions?'
            ],
            [
                'Python Lab: Basic programs - factorial, Fibonacci, prime check, palindrome, list/dict operations, file read/write. NumPy: Array creation, reshape, slice, matrix multiply, mean/std.',
                "Pandas: df = pd.read_csv('data.csv'); df.head(); df.describe(); df.groupby('col').sum(); df.dropna(); df.fillna(0); Data filtering and merging.",
                'Matplotlib: plt.plot(x,y); plt.bar(x,y); plt.hist(data); plt.scatter(x,y); plt.title(); plt.show(). Seaborn: sns.heatmap(corr); sns.pairplot(df); sns.boxplot(x,y,data=df).',
                'GUI (Tkinter): root = Tk(); Label(root,text=\'Hello\').pack(); Entry(root).pack(); Button(root,command=callback).pack(); mainloop().',
                'Viva: List vs Tuple vs Set? NumPy array kya hai? DataFrame vs Series? Lambda kya hai? Exceptions kaise handle karte hain?'
            ],
            [
                'Python Lab: Basic programs - factorial, Fibonacci, prime check, palindrome, list/dict operations, file read/write. NumPy: Array creation, reshape, slice, matrix multiply, mean/std.',
                "Pandas: df = pd.read_csv('data.csv'); df.head(); df.describe(); df.groupby('col').sum(); df.dropna(); df.fillna(0); Data filtering and merging.",
                'Matplotlib: plt.plot(x,y); plt.bar(x,y); plt.hist(data); plt.scatter(x,y); plt.title(); plt.show(). Seaborn: sns.heatmap(corr); sns.pairplot(df); sns.boxplot(x,y,data=df).',
                'GUI (Tkinter): root = Tk(); Label(root,text=\'Hello\').pack(); Entry(root).pack(); Button(root,command=callback).pack(); mainloop().',
                'Viva: List vs Tuple vs Set? NumPy array enu? DataFrame vs Series? Lambda enu? Exceptions hege handle maduttare?'
            ]
        ),
        (
            'daa_lab',
            [
                'DAA Lab practical',
                'DAA Lab viva',
                'DAA Lab program',
                'Design and Analysis of Algorithms Lab',
                'Sorting program lab',
                'Searching program lab',
                'Greedy algorithm program',
                'Dynamic programming lab',
                'Graph algorithm program',
                'DAA Lab assignment',
                'Algorithm lab practical'
            ],
            [
                'DAA Lab practical kya hai',
                'DAA Lab viva question',
                'DAA Lab program',
                'Design and Analysis of Algorithms Lab',
                'Sorting program lab',
                'Searching program lab',
                'Greedy algorithm program',
                'Dynamic programming lab',
                'Graph algorithm program',
                'DAA Lab assignment',
                'DAA lab experiment'
            ],
            [
                'DAA Lab practical enu',
                'DAA Lab viva prashne',
                'DAA Lab program',
                'Design and Analysis of Algorithms Lab',
                'Sorting program lab',
                'Searching program lab',
                'Greedy algorithm program',
                'Dynamic programming lab',
                'Graph algorithm program',
                'DAA Lab assignment',
                'DAA lab experiment'
            ],
            [
                'DAA Lab: Sorting - Bubble Sort O(n^2), Selection Sort, Insertion Sort, Merge Sort O(n log n), Quick Sort O(n log n avg), Heap Sort. Searching - Linear O(n), Binary O(log n).',
                'Greedy: Fractional Knapsack, Activity Selection, Huffman Coding, Prim\'s MST, Kruskal\'s MST, Dijkstra\'s Shortest Path. Make locally optimal choices.',
                'Dynamic Programming: 0/1 Knapsack, Longest Common Subsequence, Matrix Chain Multiplication, Coin Change. Key: Optimal substructure + overlapping subproblems. Memoization vs tabulation.',
                'Graph: DFS (recursion/stack), BFS (queue), shortest path algorithms, minimum spanning tree, topological sort, cycle detection. Represent graphs using adjacency list/matrix.',
                'Viva: Time complexity notation? Divide and conquer? Greedy vs DP? P vs NP? Backtracking? What is amortized analysis?'
            ],
            [
                'DAA Lab: Sorting - Bubble Sort O(n^2), Selection Sort, Insertion Sort, Merge Sort O(n log n), Quick Sort O(n log n avg), Heap Sort. Searching - Linear O(n), Binary O(log n).',
                'Greedy: Fractional Knapsack, Activity Selection, Huffman Coding, Prim\'s MST, Kruskal\'s MST, Dijkstra\'s Shortest Path. Make locally optimal choices.',
                'Dynamic Programming: 0/1 Knapsack, Longest Common Subsequence, Matrix Chain Multiplication, Coin Change. Key: Optimal substructure + overlapping subproblems. Memoization vs tabulation.',
                'Graph: DFS (recursion/stack), BFS (queue), shortest path algorithms, minimum spanning tree, topological sort, cycle detection. Represent graphs using adjacency list/matrix.',
                'Viva: Time complexity notation? Divide and conquer? Greedy vs DP? P vs NP? Backtracking? What is amortized analysis?'
            ],
            [
                'DAA Lab: Sorting - Bubble Sort O(n^2), Selection Sort, Insertion Sort, Merge Sort O(n log n), Quick Sort O(n log n avg), Heap Sort. Searching - Linear O(n), Binary O(log n).',
                'Greedy: Fractional Knapsack, Activity Selection, Huffman Coding, Prim\'s MST, Kruskal\'s MST, Dijkstra\'s Shortest Path. Make locally optimal choices.',
                'Dynamic Programming: 0/1 Knapsack, Longest Common Subsequence, Matrix Chain Multiplication, Coin Change. Key: Optimal substructure + overlapping subproblems. Memoization vs tabulation.',
                'Graph: DFS (recursion/stack), BFS (queue), shortest path algorithms, minimum spanning tree, topological sort, cycle detection. Represent graphs using adjacency list/matrix.',
                'Viva: Time complexity notation? Divide and conquer? Greedy vs DP? P vs NP? Backtracking? What is amortized analysis?'
            ]
        ),
        (
            'internet_technologies_lab',
            [
                'Internet Technologies Lab practical',
                'Internet Technologies Lab viva',
                'HTTP lab experiment',
                'DNS lab practical',
                'Socket programming lab',
                'Web protocols lab',
                'Internet tech lab assignment',
                'Network layer lab',
                'OSI model lab'
            ],
            [
                'Internet Technologies Lab practical kya hai',
                'Internet Technologies Lab viva question',
                'HTTP lab experiment',
                'DNS lab practical',
                'Socket programming lab',
                'Web protocols lab',
                'Internet tech lab assignment',
                'Network layer lab',
                'OSI model lab'
            ],
            [
                'Internet Technologies Lab practical enu',
                'Internet Technologies Lab viva prashne',
                'HTTP lab experiment',
                'DNS lab practical',
                'Socket programming lab',
                'Web protocols lab',
                'Internet tech lab assignment',
                'Network layer lab',
                'OSI model lab'
            ],
            [
                'Internet Technologies Lab covers protocols like HTTP, DNS, TCP/IP, SSL/TLS and network services. Practical work includes socket programming, packet inspection, subnetting, and OSI model analysis.',
                'Viva: What is HTTP? How does DNS resolve a domain? What are the OSI layers? Explain TCP vs UDP, DNS record types, SSL/TLS purpose, and how routers forward packets.'
            ],
            [
                'Internet Technologies Lab mein HTTP, DNS, TCP/IP, SSL/TLS jaise protocols cover kiye jaate hain. Practical tasks mein socket programming, packet inspection, subnetting, aur OSI model analysis hota hai.',
                'Viva: HTTP kya hai? DNS domain ko kaise resolve karta hai? OSI layers kya hain? TCP vs UDP, DNS record types, SSL/TLS ka purpose, router packets kaise forward karta hai.'
            ],
            [
                'Internet Technologies Lab nalli HTTP, DNS, TCP/IP, SSL/TLS thara protocols cover agutte. Practical tasks alli socket programming, packet inspection, subnetting, mattu OSI model analysis irutte.',
                'Viva: HTTP enu? DNS domain na hege resolve madutte? OSI layers yenu? TCP vs UDP, DNS record types, SSL/TLS purpose yenu, router packets na hege forward madutte?'
            ]
        ),
        (
            'data_analytics_lab',
            [
                'Data Analytics Lab practical',
                'Data Analytics Lab viva',
                'Pandas lab program',
                'Matplotlib lab exercise',
                'Data cleaning lab',
                'Data visualization lab',
                'Analytics lab assignment',
                'Exploratory data analysis lab',
                'Data analytics experiment'
            ],
            [
                'Data Analytics Lab practical kya hai',
                'Data Analytics Lab viva question',
                'Pandas lab program',
                'Matplotlib lab exercise',
                'Data cleaning lab',
                'Data visualization lab',
                'Analytics lab assignment',
                'Exploratory data analysis lab',
                'Data analytics experiment'
            ],
            [
                'Data Analytics Lab practical enu',
                'Data Analytics Lab viva prashne',
                'Pandas lab program',
                'Matplotlib lab exercise',
                'Data cleaning lab',
                'Data visualization lab',
                'Analytics lab assignment',
                'Exploratory data analysis lab',
                'Data analytics experiment'
            ],
            [
                'Data Analytics Lab includes reading datasets, cleaning data, analyzing trends, and creating visualizations with Pandas and Matplotlib. Common tasks: groupby, pivot tables, missing value handling, and plotting charts.',
                'Viva: How do you load a CSV in Pandas? What is groupby? How do you handle missing values? What types of charts are used for categorical vs numerical data?'
            ],
            [
                'Data Analytics Lab mein datasets read karna, data clean karna, trends analyze karna, aur Pandas aur Matplotlib se visualizations banana aata hai. Common tasks: groupby, pivot tables, missing values handle karna, aur charts banana.',
                'Viva: Pandas mein CSV kaise load karte hain? Groupby kya hai? Missing values ko kaise handle karte hain? Categorical aur numerical data ke liye kaunse charts use hote hain?'
            ],
            [
                'Data Analytics Lab nalli datasets na read madodu, data clean madodu, trends analyze madodu, mattu Pandas mattu Matplotlib use madi visualizations madodu barutte. Common tasks: groupby, pivot tables, missing values handle madodu, mattu charts madodu.',
                'Viva: Pandas alli CSV hege load madutte? Groupby enu? Missing values na hege handle madutte? Categorical mattu numerical data ge yava charts use maduttare?'
            ]
        ),
        (
            'web_programming_lab',
            [
                'Web Programming Lab practical',
                'Web Programming Lab viva',
                'HTML CSS JS lab',
                'Web application lab',
                'Frontend development lab',
                'Web framework lab',
                'Responsive design lab',
                'Website lab experiment',
                'Web programming assignment'
            ],
            [
                'Web Programming Lab practical kya hai',
                'Web Programming Lab viva question',
                'HTML CSS JS lab',
                'Web application lab',
                'Frontend development lab',
                'Web framework lab',
                'Responsive design lab',
                'Website lab experiment',
                'Web programming assignment'
            ],
            [
                'Web Programming Lab practical enu',
                'Web Programming Lab viva prashne',
                'HTML CSS JS lab',
                'Web application lab',
                'Frontend development lab',
                'Web framework lab',
                'Responsive design lab',
                'Website lab experiment',
                'Web programming assignment'
            ],
            [
                'Web Programming Lab focuses on HTML, CSS, JavaScript, responsive design, and simple web apps. Common experiments include form handling, DOM manipulation, AJAX requests, and connecting frontend to backend APIs.',
                'Viva: What is HTML? What is CSS box model? How does JavaScript manipulate the DOM? What is responsive design? How does client-server communication work?' 
            ],
            [
                'Web Programming Lab mein HTML, CSS, JavaScript, responsive design, aur simple web apps par focus hota hai. Common experiments mein form handling, DOM manipulation, AJAX requests, aur frontend-backend API connection shamil hain.',
                'Viva: HTML kya hai? CSS box model kya hai? JavaScript DOM ko kaise manipulate karta hai? Responsive design kya hai? Client-server communication kaise kaam karti hai?'
            ],
            [
                'Web Programming Lab nalli HTML, CSS, JavaScript, responsive design, mattu simple web apps mele focus idde. Common experiments alli form handling, DOM manipulation, AJAX requests, mattu frontend-backend API connection idde.',
                'Viva: HTML enu? CSS box model enu? JavaScript DOM na hege manipulate madutte? Responsive design enu? Client-server communication hege kelasa madutte?'
            ]
        ),
        (
            'machine_learning_lab',
            [
                'Machine Learning Lab practical',
                'Machine Learning Lab viva',
                'ML Lab experiment',
                'Neural network lab',
                'Classification lab',
                'Regression lab',
                'Model training lab',
                'Data science lab',
                'Machine Learning lab assignment'
            ],
            [
                'Machine Learning Lab practical kya hai',
                'Machine Learning Lab viva question',
                'ML Lab experiment',
                'Neural network lab',
                'Classification lab',
                'Regression lab',
                'Model training lab',
                'Data science lab',
                'Machine Learning lab assignment'
            ],
            [
                'Machine Learning Lab practical enu',
                'Machine Learning Lab viva prashne',
                'ML Lab experiment',
                'Neural network lab',
                'Classification lab',
                'Regression lab',
                'Model training lab',
                'Data science lab',
                'Machine Learning lab assignment'
            ],
            [
                'Machine Learning Lab includes training models on datasets, working with supervised and unsupervised learning, and evaluating accuracy. Typical experiments include linear regression, logistic regression, decision trees, and clustering.',
                'Viva: What is supervised learning? What is overfitting? How do you evaluate a model? What is a confusion matrix? What is feature engineering?'
            ],
            [
                'Machine Learning Lab mein datasets par models train karna, supervised aur unsupervised learning se kaam lena, aur accuracy evaluate karna shamil hai. Typical experiments mein linear regression, logistic regression, decision trees, aur clustering hote hain.',
                'Viva: Supervised learning kya hai? Overfitting kya hai? Model ko kaise evaluate karte hain? Confusion matrix kya hai? Feature engineering kya hai?'
            ],
            [
                'Machine Learning Lab nalli datasets mele models train madodu, supervised mattu unsupervised learning mele kelasa madodu, mattu accuracy evaluate madodu shamil agutte. Typical experiments alli linear regression, logistic regression, decision trees, mattu clustering idde.',
                'Viva: Supervised learning enu? Overfitting yenu? Model na hege evaluate madutte? Confusion matrix enu? Feature engineering enu?'
            ]
        ),
        (
            'mobile_app_development_lab',
            [
                'Mobile App Development Lab practical',
                'Mobile App Dev Lab viva',
                'Android lab program',
                'Flutter lab experiment',
                'React Native lab',
                'App deployment lab',
                'Mobile app lab assignment',
                'iOS lab practical',
                'Mobile application lab'
            ],
            [
                'Mobile App Development Lab practical kya hai',
                'Mobile App Dev Lab viva question',
                'Android lab program',
                'Flutter lab experiment',
                'React Native lab',
                'App deployment lab',
                'Mobile app lab assignment',
                'iOS lab practical',
                'Mobile application lab'
            ],
            [
                'Mobile App Development Lab practical enu',
                'Mobile App Dev Lab viva prashne',
                'Android lab program',
                'Flutter lab experiment',
                'React Native lab',
                'App deployment lab',
                'Mobile app lab assignment',
                'iOS lab practical',
                'Mobile application lab'
            ],
            [
                'Mobile App Development Lab covers building Android/iOS apps, UI design, event handling, and deployment. Common experiments include simple calculator apps, ToDo lists, and API-based data fetching in Flutter or React Native.',
                'Viva: What is an Activity/Fragment? How do you handle button clicks? What is an emulator? How do you publish an app to Google Play or App Store?'
            ],
            [
                'Mobile App Development Lab mein Android/iOS apps banana, UI design, event handling, aur deployment cover hota hai. Common experiments mein calculator apps, ToDo lists, aur API-based data fetching in Flutter ya React Native shamil hain.',
                'Viva: Activity/Fragment kya hai? Button clicks ko kaise handle karte hain? Emulator kya hota hai? App Google Play ya App Store par kaise publish karte hain?'
            ],
            [
                'Mobile App Development Lab nalli Android/iOS apps build madodu, UI design, event handling, mattu deployment cover agutte. Common experiments alli calculator apps, ToDo lists, mattu API-based data fetching in Flutter athava React Native idde.',
                'Viva: Activity/Fragment yenu? Button clicks na hege handle madutte? Emulator yenu? App na Google Play athava App Store ge hege publish madutte?'
            ]
        )
    ]


def main():
    intents = load_intents()
    added = 0

    for lab_intent in get_lab_intents():
        if add_intent(intents, *lab_intent):
            added += 1

    if added:
        save_intents(intents)
        print(f'Saved {added} new lab intent(s) to intents.json')
    else:
        print('No new lab intents were added. Existing tags are already present.')


if __name__ == '__main__':
    main()
