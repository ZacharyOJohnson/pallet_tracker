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

`zacho@ZacharyJohnson:~/pallet_tracker$ python3 main.py`

```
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

### Object-Oriented Design Concepts Demonstrated
I began the code in the `Pallet` **inheritance** hierarchy in `pallets.py`. There, I created the `Pallet` class as the template **abstract base class** (ABC) from which its two `Pallet` subclasses descend.

I used **abstraction** to define the `max_weight()` method in class `Pallet` without implementation details because the two `Pallet` subclasses define their own respective max weight capacities. In those subclasses, I **override this abstract method** and have each return its own max weight.

Though the subclasses both return `self.MAX_WEIGHT`, I still chose to make the `max_weight()` method abstract in the ABC for two main reasons: it ensures a `Pallet` object can never be created directly (only its two children should have objects created from them), and any future `Pallet` subclasses added will have enforced max weights, or Python will not allow them to have objects created.

The `Pallet` inheritance hierarchy also uses **encapsulation** to make a pallet object's weight and hazard type internal through the use of getters and validating setters. This is further demonstrated in the classes' `__str__()` method, which uses the getters to read the pallet object's internal data values instead of directly accessing them.

In `dao.py`, I implement an **interface**: an abstract base class (`PalletDAO`) with only abstract methods for modifying and accessing object data. The main program file creates an object from `PalletDAO`'s subclass, `MemoryPalletDAO`, passing it to `controller.py` to handle the workflow, however any other implementation of the `PalletDAO` interface could be feasibly passed into the controller file to run the program.

Further, only the `MemoryPalletDAO` subclass has access to the dictionary that stores saved object data, which is an example of **information hiding**: hiding details of a program's handling of data so that the code is easier to read and extend in the future.

When the user selects option 2 in the menu (list all inventory), if there is at least 1 pallet in inventory, the controller calls the view's method for looping through and listing all pallets in inventory. This iterates through every pallet object's string representation method (defined in the `Pallet` subclasses), showing pallet's relevant data without checking for pallet type or hazard class. This ability to display the data of each object in a list/dictionary without defining particulars demonstrates **polymorphism**.

## Background

I built this as practice for an object-oriented programming course in my software engineering degree. I work in warehouse operations, so I chose a domain I know well already.

The project spec was written with help from Claude AI (see [SPEC.md](SPEC.md) file), however no code is AI-generated.

## Future Work

### Current limitations
- **No persistence to disk**: data is only stored in memory, is lost on exit of the program.
- Weights are whole numbers only (no decimals)
- Pallets can only have one hazard class

### Planned improvements
- **Persistent storage:** add a `FilePalletDAO` (JSON) and/or `SQLitePalletDAO`,
  swapped in through the existing `PalletDAO` interface by changing one line in `main.py`.
- **Unit tests:** `pytest` tests for weight validation, hazard-type validation,
  and overweight detection.
- Improve weight and hazard class features