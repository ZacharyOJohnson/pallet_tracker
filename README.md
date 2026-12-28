# Pallet Tracker

A Python CLI inventory tool for warehouse pallets that I am building to practice object-oriented design principles. It supports receiving, locating, listing, editing, and deleting different pallet types. It also flags pallets that exceed their type's weight capacity. 

## Features

A pallet handling workflow menu of 6 options: 1) Receive/Save a pallet, 2) List all pallets, 3) Find pallet by ID, 4) Change pallet weight, 5) Delete pallet, and 6) to Quit the program.

As of writing (Dec 27 2026), the data created during a run of the program does not persist to disk after the program ends.

## How to Run

**Requirements:** Python 3.10 or newer. No external packages; the app uses only the standard library.

1. Clone the repository:
   ```bash
   git clone https://github.com/ZacharyOJohnson/pallet_tracker.git
   cd pallet_tracker
   ```
2. Start the program:
   ```bash
   python3 main.py
   ```
   On Windows, use `python main.py` or `py main.py`.
3. Choose an option from the menu.


## Usage/Example Session

```zacho@ZacharyJohnson:~/pallet_tracker$ python3 main.py 
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
1
ID: 5QA-1
Normal or Hazmat (N/H): H
Weight: 923 
Hazard type: Poison
Pallet has been put away in inventory
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
1
ID: 9BK-3
Normal or Hazmat (N/H): N
Weight: 33
Pallet has been put away in inventory
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
2
ID:5QA-1, 923lb, Hazmat (Poison)
ID:9BK-3, 33lb, Normal
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
3
Enter pallet ID to query: 9BK-3
ID:9BK-3, 33lb, Normal
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
4
Enter pallet ID to change its weight: 5QA-1
Enter new weight: 5000
Weight has been changed
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
2
ID:5QA-1, 5000lb, Hazmat (Poison), OVERWEIGHT
ID:9BK-3, 33lb, Normal
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
5
Enter pallet ID to delete from inventory: 5QA-1
ID:5QA-1, 5000lb, Hazmat (Poison)
This pallet has been deleted from inventory
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
2
ID:9BK-3, 33lb, Normal
 -----------------------------------------------
|     Enter number to select workflow:          |
 -----------------------------------------------
           |1| Receive       |
           |2| List          |
           |3| Find          |
           |4| Change        |
           |5| Delete        |
           |6| Quit Workflow |
            -----------------
6
```

## Design

### Architecture diagram
```mermaid
flowchart LR
    main[main.py] -- creates --> dao[MemoryPalletDAO]
    main -- creates, passing in the DAO --> controller[PalletController]
    controller -- calls --> dao
    controller -- calls --> view[PalletView]
    controller -- creates --> pallets[Pallet objects<br>pallets.py]
    dao -- stores --> pallets
    view -- displays --> pallets
```

### OOP Concepts Demonstrated
   WIP

## Background

I built this as practice for an object-oriented programming course in my software engineering degree. I work in warehouse operations, so I chose a domain I know well already.

The project spec was written with help from Claude AI (see [SPEC.md](SPEC.md) file), however no code is AI-generated.

## Future Work