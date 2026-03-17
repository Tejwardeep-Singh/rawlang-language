# 🚀 RawLang — A Custom Programming Language

<p align="center">
  <img src="assets/logo.png" width="140"/>
</p>

---

## ✨ Overview

**RawLang** is a custom programming language built completely from scratch using Python.
It includes its own **lexer, parser, AST, interpreter, CLI, and VS Code extension**.

This project demonstrates how a real programming language works internally — from code parsing to execution.

---

## ⚡ Features

### 🧠 Core Language

* Variables and assignments
* Arithmetic operations (`+ - * /`)
* Conditional statements (`if / else`)
* Loops:

  * `while`
  * `for`
* Functions:

  * Parameters
  * Return values

---

### 🖥️ Runtime & CLI

* Run `.raw` files using CLI
* Interactive REPL support

```bash
rawlang program.raw
```

---

### 🎨 VS Code Support

* Syntax highlighting
* Custom `.raw` file icon
* Language recognition

---

## 🧪 Example Code

```raw
func add(a,b){
    return a + b
}

x = in

if x > 5 {
    out(add(x,10))
}
else {
    out("Value too small")
}

for i = 0 to 5 {
    out(i)
}
```

---

## 🏗️ Architecture

RawLang is built using classic compiler design principles:

```
Source Code (.raw)
        ↓
      Lexer
        ↓
      Parser
        ↓
        AST
        ↓
   Interpreter
        ↓
     Output
```

---

## 📂 Project Structure

```
rawlang/
│
├── lexer.py          # Tokenizer
├── parser.py         # Syntax analysis
├── ast_nodes.py      # AST definitions
├── interpreter.py    # Execution engine
├── rawlang.py        # CLI runner
│
├── assets/           # Logo & branding
├── icons/            # VS Code icon
├── syntaxes/         # Syntax highlighting
│
├── README.md
├── LICENSE
└── package.json
```

---

## 🚀 Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/Tejwardeep-Singh/rawlang
cd rawlang
```

---

### 2️⃣ Run RawLang

```bash
python rawlang.py test.raw
```

---

### 3️⃣ (Optional) Global CLI

```bash
pip install .
```

Then:

```bash
rawlang test.raw
```

---

## 🎯 Language Syntax

### Variables

```raw
x = 10
y = 20
```

---

### Conditionals

```raw
if x > y {
    out("x is greater")
}
else {
    out("y is greater")
}
```

---

### While Loop

```raw
x = 0

while x < 5 {
    out(x)
    x = x + 1
}
```

---

### For Loop

```raw
for i = 0 to 5 {
    out(i)
}
```

---

### Functions

```raw
func multiply(a,b){
    return a * b
}

out(multiply(5,10))
```

---

## 🧠 Concepts Implemented

* Lexical Analysis (Lexer)
* Syntax Parsing (Recursive Descent Parser)
* Abstract Syntax Tree (AST)
* Interpreter Design
* Symbol Table Management
* Function Execution Context

---

## 🌍 Vision

RawLang aims to evolve into:

* A beginner-friendly scripting language
* A full development ecosystem
* A language with compiler and standard library

---

## 🔥 Future Plans

* Arrays / Lists
* Error handling improvements
* Auto-completion in VS Code
* Debugging support
* Package manager

---

## 🤝 Contributing

Contributions are welcome!

Feel free to:

* Improve language features
* Optimize interpreter
* Add tooling support

---

## 👨‍💻 Author

**Tejwardeep Singh**

* GitHub: https://github.com/Tejwardeep-Singh
* LinkedIn: https://www.linkedin.com/in/tejwardeep-singh/

---

## ⭐ Support

If you like this project:

👉 Star the repo
👉 Share with others
👉 Build something using RawLang

---

<p align="center">
  ⚡ Built from scratch — RawLang ⚡
</p>
