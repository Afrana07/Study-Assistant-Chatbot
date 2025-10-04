qa_dict = {
    "python": {
        "list": "A list in Python is a collection of items enclosed in square brackets [].",
        "tuple": "A tuple is an immutable sequence in Python, defined using parentheses ().",
        "dictionary": "A dictionary stores key-value pairs in Python, defined using {}.",
        "set": "A set is an unordered collection of unique elements in Python.",
        "string": "String is a sequence of characters enclosed in single or double quotes.",
        "int": "Integer (int) represents whole numbers in Python.",
        "float": "Float represents decimal numbers in Python.",
        "if": "If statement is used for conditional execution in Python.",
        "else": "Else is used to provide alternative code block if 'if' condition is False.",
        "elif": "Elif allows multiple conditions in Python conditional statements.",
        "for": "For loop iterates over a sequence (list, tuple, string).",
        "while": "While loop executes code repeatedly while a condition is True.",
        "function": "Function is a reusable block of code defined using 'def' keyword.",
        "return": "Return statement is used to send a result back from a function.",
        "lambda": "Lambda is an anonymous function in Python.",
        "class": "Class is a blueprint for creating objects in Python (OOP).",
        "object": "Object is an instance of a class in Python.",
        "inheritance": "Inheritance allows a class to acquire properties of another class.",
        "exception": "Exception handling manages errors using try, except blocks.",
        "import": "Import is used to include modules and libraries in Python.",
        "break": "Break statement is used to exit a loop prematurely.",
        "continue": "Continue statement is used to skip the current iteration of a loop.",
        "pass": "Pass is a null statement used as a placeholder.",
        "with": "With statement simplifies exception handling and resource management.",
        "open": "Open function is used to open a file in Python."
    },
    "sql": {
        "select": "SELECT statement is used to fetch data from a database table.",
        "insert": "INSERT statement adds new records into a table.",
        "update": "UPDATE statement modifies existing records in a table.",
        "delete": "DELETE statement removes records from a table.",
        "create": "CREATE statement is used to create tables, databases, or indexes.",
        "drop": "DROP statement deletes tables or databases permanently.",
        "alter": "ALTER statement modifies table structure (add/drop columns).",
        "where": "WHERE clause filters records based on a condition.",
        "order by": "ORDER BY sorts the result set in ascending or descending order.",
        "group by": "GROUP BY groups rows that have the same values in columns.",
        "join": "JOIN combines rows from two or more tables based on a related column.",
        "inner join": "INNER JOIN returns only matching rows from both tables.",
        "left join": "LEFT JOIN returns all rows from the left table and matching rows from the right table.",
        "right join": "RIGHT JOIN returns all rows from the right table and matching rows from the left table.",
        "distinct": "DISTINCT removes duplicate rows from the result set.",
        "like": "LIKE is used for pattern matching in SQL.",
        "between": "BETWEEN filters data within a range of values.",
        "and": "AND combines multiple conditions, returns True if all are True.",
        "or": "OR combines multiple conditions, returns True if any is True.",
        "primary key": "PRIMARY KEY uniquely identifies each record in a table.",
        "foreign key": "FOREIGN KEY establishes a relationship between two tables.",
        "unique": "UNIQUE constraint ensures all values in a column are different.",
        "not null": "NOT NULL constraint ensures that a column cannot have a null value.",
        "index": "INDEX creates an index on a table column to improve query performance.",
        "auto_increment": "AUTO_INCREMENT automatically generates a unique value for new records."
    },
    "java": {
        "class": "Class in Java is a blueprint to create objects.",
        "object": "Object is an instance of a class in Java.",
        "inheritance": "Inheritance allows a class to acquire properties of another class.",
        "interface": "Interface in Java is a blueprint for classes with abstract methods.",
        "extends": "Extends keyword is used to inherit a class in Java.",
        "implements": "Implements keyword is used for implementing an interface.",
        "abstract": "Abstract class cannot be instantiated and may contain abstract methods.",
        "method": "A method is a block of code that performs a task in Java.",
        "variable": "A variable stores data values in Java.",
        "int": "Int is a primitive data type for integers in Java.",
        "float": "Float is a primitive data type for decimal numbers in Java.",
        "double": "Double is a primitive data type for double-precision numbers.",
        "string": "String is a class in Java to store sequence of characters.",
        "public": "Public is an access modifier that allows visibility everywhere.",
        "private": "Private is an access modifier visible only inside the class.",
        "protected": "Protected is an access modifier visible in package and subclasses.",
        "static": "Static keyword defines class-level methods or variables.",
        "final": "Final keyword defines constants or prevents inheritance.",
        "constructor": "A constructor initializes an object in Java.",
        "super": "Super keyword refers to parent class objects or constructors.",
        "this": "This keyword refers to the current object.",
        "try": "Try block is used to catch exceptions in Java.",
        "catch": "Catch block handles exceptions in Java.",
        "throw": "Throw keyword is used to explicitly throw exceptions.",
        "throws": "Throws keyword declares exceptions a method can throw."
    },
    "javascript": {
        "function": "A function in JavaScript is a block of code designed to perform a task.",
        "var": "Var declares a variable in JavaScript (function scoped).",
        "let": "Let declares a block-scoped variable in JavaScript.",
        "const": "Const declares a constant variable in JavaScript.",
        "array": "Array stores multiple values in a single variable in JavaScript.",
        "object": "Object stores key-value pairs in JavaScript.",
        "if": "If statement executes code if condition is true.",
        "else": "Else provides an alternative if the if condition is false.",
        "switch": "Switch executes code based on matching cases.",
        "for": "For loop repeats code a specified number of times.",
        "while": "While loop repeats code while condition is true.",
        "do": "Do-while loop executes code at least once and then checks condition.",
        "class": "Class is a template for creating objects in JavaScript.",
        "constructor": "Constructor initializes an object when a class is instantiated.",
        "this": "This refers to the current object instance.",
        "arrow function": "Arrow functions provide a shorter syntax for writing functions.",
        "promise": "Promise handles asynchronous operations in JavaScript.",
        "async": "Async declares a function that returns a promise.",
        "await": "Await pauses the async function until the promise resolves.",
        "document": "Document represents the HTML document in the DOM.",
        "getelementbyid": "getElementById selects an HTML element by its ID.",
        "addeventlistener": "Adds an event listener to an element.",
        "innerhtml": "InnerHTML sets or returns HTML content of an element.",
        "json": "JSON is used to store and exchange data in JavaScript.",
        "fetch": "Fetch API is used to make HTTP requests."
    },
    "html": {
        "div": "<div> defines a section in an HTML document.",
        "p": "<p> defines a paragraph.",
        "a": "<a> defines a hyperlink.",
        "img": "<img> embeds an image.",
        "h1": "<h1> defines a top-level heading.",
        "h2": "<h2> defines a second-level heading.",
        "ul": "<ul> defines an unordered list.",
        "ol": "<ol> defines an ordered list.",
        "li": "<li> defines a list item.",
        "form": "<form> defines an HTML form for user input.",
        "input": "<input> defines an input field.",
        "button": "<button> defines a clickable button.",
        "table": "<table> defines a table.",
        "tr": "<tr> defines a table row.",
        "td": "<td> defines a table cell.",
        "th": "<th> defines a table header cell.",
        "meta": "<meta> defines metadata about the document.",
        "link": "<link> links external resources like CSS.",
        "script": "<script> embeds JavaScript code.",
        "style": "<style> embeds CSS styling.",
        "header": "<header> defines a page header.",
        "footer": "<footer> defines a page footer.",
        "section": "<section> defines a section in a document.",
        "article": "<article> defines an independent content block.",
        "nav": "<nav> defines navigation links."
    },
    "css": {
        "color": "The color property sets the text color in CSS.",
        "background-color": "Sets the background color of an element.",
        "font-size": "Sets the font size of text.",
        "font-family": "Sets the font type for text.",
        "margin": "Defines space outside an element.",
        "padding": "Defines space inside an element.",
        "border": "Sets border properties of an element.",
        "display": "Sets how an element is displayed (block, inline, etc.).",
        "position": "Sets the positioning of an element (static, relative, absolute, fixed).",
        "top": "Sets the top position of an element.",
        "bottom": "Sets the bottom position of an element.",
        "left": "Sets the left position of an element.",
        "right": "Sets the right position of an element.",
        "flex": "Defines a flex container for flexible layouts.",
        "justify-content": "Aligns items horizontally in a flex container.",
        "align-items": "Aligns items vertically in a flex container.",
        "grid": "Defines a grid container for layout.",
        "grid-template-columns": "Defines the number of columns in a grid.",
        "grid-template-rows": "Defines the number of rows in a grid.",
        "text-align": "Sets horizontal text alignment.",
        "line-height": "Sets the space between lines of text.",
        "overflow": "Controls content overflow behavior.",
        "visibility": "Controls whether an element is visible.",
        "z-index": "Sets stack order of elements.",
        "cursor": "Specifies the type of cursor when hovering over an element."
    }
}


def get_answer(lang, question):
    question = question.lower()
    if lang in qa_dict:
        for keyword in qa_dict[lang]:
            if keyword in question:
                return qa_dict[lang][keyword]
    return "Sorry, I don't know the answer to that. Try another question!"


print("🤖 Welcome to AI Study Assistant Chatbot!")
print("Supported languages: Python, SQL, Java, JavaScript, HTML, CSS")
print("Type 'exit' to quit.\n")

while True:
    lang = input("Choose language: ").lower()
    if lang == "exit":
        print("Chatbot: Goodbye! Keep studying! 📚")
        break
    if lang not in qa_dict:
        print("❌ Unsupported language. Try again.\n")
        continue
    question = input("Ask your question: ")
    if question.lower() == "exit":
        print("Chatbot: Goodbye! Keep studying! 📚")
        break
    answer = get_answer(lang, question)
    print("Chatbot:", answer, "\n")
