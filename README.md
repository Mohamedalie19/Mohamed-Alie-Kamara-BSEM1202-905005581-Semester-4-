# Asyncio Book Borrowing System

A simple Python demonstration of asynchronous programming using the `asyncio` library.

## Overview

This project simulates a library book borrowing and returning system with concurrent operations.

## Features

- **Borrow Books**: Users can borrow available books
- **Return Books**: Users can return borrowed books
- **Concurrency**: Multiple operations run concurrently using `asyncio.gather()`

## How It Works

1. A list of books is maintained with availability status
2. `borrow_book()` - Async function to borrow a book (simulated 1s delay)
3. `return_book()` - Async function to return a book (simulated 1s delay)
4. `simulate_users()` - Runs multiple borrow/return operations concurrently

## Usage

```bash
python asycino.py
```

## Sample Output

```
User 1 borrowed Python Basics
User 2: Book not available
User 1 returned Python Basics
User 3 borrowed Python Basics
```

## Requirements

- Python 3.7+

## Concepts Demonstrated

- `async`/`await` syntax
- `asyncio.gather()` for concurrent execution
- `asyncio.sleep()` for simulating delays
- Type hints with `List` and `Dict` from `typing`