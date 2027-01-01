# SplitLite

A simple group expense splitter built using Python and Streamlit.

SplitLite helps a group keep track of shared expenses, calculate who owes money to whom, and simplify group payments so that fewer transactions are needed.

## Live Demo 
Click - https://splitlite.streamlit.app/

## Features

- Add expenses and split them between group members.
- Calculate the net balance of each person.
- Simplify debts using a greedy two-pointer approach.
- Dashboard showing total spend, number of bills and minimum transfers.
- Bar chart to visualise individual balances.
- Delete an individual expense with a single click.
- Load sample expenses using the "Load Demo Trip" button in the sidebar.
- Save expenses locally in a JSON file (`expenses.json`).
- 8 automated unit tests for checking the calculation logic.

## Project Structure

- `app.py` - Handles the Streamlit interface and dashboard.
- `logic.py` - Contains `calculate_balances()` and `simplify_debts()`.
- `storage.py` - Handles saving and loading expenses from JSON.
- `test_logic.py` - Contains unit tests for the calculation logic using Python assertions.
- `requirements.txt` - Contains the required Python libraries.

## How the Logic Works

The main part of this project is calculating everyone's balance and then simplifying the debts.

### 1. Calculating Balances

Whenever an expense is added:

- The person who paid gets credited with the full amount.
- Each participant gets charged their equal share.
- The difference gives us their net balance.

For example, if Aman pays Rs. 300 for three people:

- Aman paid Rs. 300 and his share is Rs. 100. His net balance is +200.
- Riya paid nothing and owes Rs. 100. Her net balance is -100.
- Kabir paid nothing and owes Rs. 100. His net balance is -100.

A positive balance means the person should receive money, while a negative balance means they need to pay.

### 2. Simplifying Debts

SplitLite uses a greedy two-pointer approach for settling the balances.

The basic steps are:

1. Separate people who need to receive money and people who owe money.
2. Sort both groups by their outstanding balances.
3. Match a person who owes money with someone who needs to receive it.
4. Settle the smaller of the two outstanding amounts.
5. Move to the next person once a balance is settled.

A tolerance of `0.01` is used to handle small floating-point rounding differences.

### 3. Complexity

Let:
- `M` be the number of expenses.
- `N` be the number of unique participants.

The overall time complexity is **O(M + N log N)**.

The space complexity is **O(N)**.

The calculation of balances takes O(M + N), sorting takes O(N log N), and matching debts takes O(N).

--Why did I use a greedy approach?

Finding the absolute minimum number of transactions is a harder problem related to Subset Sum, which is NP-complete.

An exact solution can take exponential time in the worst case.

I used a greedy approach because it is simpler and much more efficient for this project. It also guarantees that the number of transfers will not exceed N - 1 for N participants.

It may not always find the absolute minimum possible number of transfers, but it provides a practical solution.

## Testing

The project includes 8 automated unit tests using Python's built-in `assert` statements.

The tests cover:

- Chain debt collapse.
- Floating-point calculations such as `100 / 3`.
- Payer not included in the participants list.
- Empty groups.
- Groups where everyone is already settled.
- Zero-sum balance invariant.
- N - 1 maximum transfer invariant.

To run the tests:

```bash
python test_logic.py
```

## Running the Project Locally

First, clone the repository:

```bash
git clone https://github.com/codermax707/SplitLite.git
cd SplitLite
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
py -3.13 -m streamlit run app.py
```

The application should open at `http://localhost:8501`.

## What I Learned

While building this project, I got to work with:

- Python functions, lists and dictionaries.
- Splitting code into separate modules.
- Greedy algorithms and time complexity.
- JSON file handling.
- Building interfaces with Streamlit.
- Writing unit tests.
- Using Git and GitHub.

This is one of my first projects, and I hope to keep improving it as I learn more about programming.