# Pallet tracker practice project spec

Dec 24, 2026 · @Zachary Johnson

## Goal and ground rules

Build a command-line app that receives, lists, finds, edits and removes pallets, stored in memory through a DAO. It practices every concept the performance assessment tests, at about 50 to 70% of its size: one evening, roughly 150 to 200 lines.

- **Start without notes.** Try each part from memory first.
- **When stuck, use only your own handwritten notes.** No search, no AI help, until you’re done.
- **Keep a lookup list.** Write down every topic you had to check. That list is the real result: it shows what to review before the PA.

## Classes to build

Six classes, each with one job. The concept each one practices is in the last column.

| Class | Role | What it must do | Practices |
| --- | --- | --- | --- |
| `Pallet` | Model, abstract base class | Stores an ID and a weight. Weight is private, with a getter and a setter that rejects negatives; the constructor goes through the setter. Abstract `max_weight()`. Regular `is_overweight()` written once here. `__str__` returns ID and weight. | Abstraction, encapsulation |
| `StandardPallet` | Subclass of `Pallet` | Max weight 2,500 lb. Calls `super().__init__(...)`. Overrides `max_weight()` and `__str__`. | Inheritance, overriding |
| `HazmatPallet` | Subclass of `Pallet` | Max weight 1,500 lb. Also stores a hazard class, such as “flammable”. Calls `super().__init__(...)`. Overrides `max_weight()` and `__str__` (extends the parent’s string). | Inheritance, extending with `super()` |
| `PalletDAO` | Interface | ABC with only abstract methods: `save(pallet)`, `get(pallet_id)`, `get_all()`, `delete(pallet_id)`. | Interfaces |
| `MemoryPalletDAO` | Implements `PalletDAO` | Stores pallets in a dictionary keyed by ID. The only class that touches the dictionary. | Information hiding, DAO |
| `PalletController` | Controller | Is handed a `PalletDAO` in its constructor instead of creating one. Runs the menu loop, reads input, calls the DAO. Never touches the dictionary directly. | Composition, dependency injection, MVC |

Printing can live in a small `PalletView` class or in clearly separated controller methods. Either way, keep display code out of `Pallet` and the DAO.

## Menu behavior

The menu has five actions plus quit, matching the PA’s create, find, edit and cancel workflow.

```
1) Receive  2) List  3) Find  4) Edit  5) Remove  6) Quit
```

| Option | Behavior | Error case |
| --- | --- | --- |
| Receive | Ask for ID, type (S or H), weight, and hazard class if hazmat. Create the right subclass and save it through the DAO. | Negative weight: show the error, save nothing. |
| List | Print every pallet with `print(pallet)`, adding OVERWEIGHT where `is_overweight()` is true. The loop must not check pallet types. | No pallets: print a message. |
| Find | Ask for an ID and print that pallet. | Unknown ID: print a message, don’t crash. |
| Edit | Ask for an ID and a new weight, then change it through the setter. | Unknown ID, or negative weight rejected by the setter. |
| Remove | Ask for an ID and delete it through the DAO. | Unknown ID: print a message, don’t crash. |

## Sample run

Your output doesn’t need to match word for word, but it should behave like this.

```
1) Receive  2) List  3) Find  4) Edit  5) Remove  6) Quit: 1
ID: P100
Type (S/H): S
Weight: 2600
Saved.

1) Receive  2) List  3) Find  4) Edit  5) Remove  6) Quit: 1
ID: P200
Type (S/H): H
Weight: 900
Hazard class: flammable
Saved.

1) Receive  2) List  3) Find  4) Edit  5) Remove  6) Quit: 1
ID: P300
Type (S/H): S
Weight: -50
Error: weight can't be negative

1) Receive  2) List  3) Find  4) Edit  5) Remove  6) Quit: 2
P100  standard  2600 lb  OVERWEIGHT
P200  hazmat    900 lb   (flammable)

1) Receive  2) List  3) Find  4) Edit  5) Remove  6) Quit: 4
ID: P100
New weight: 2400
Updated.

1) Receive  2) List  3) Find  4) Edit  5) Remove  6) Quit: 3
ID: P100
P100  standard  2400 lb

1) Receive  2) List  3) Find  4) Edit  5) Remove  6) Quit: 5
ID: P999
No pallet with ID P999.
```

## Self-check and stretch goal

Tick each item off when your code passes it.

- [x] `Pallet()` can’t be created directly.
- [x] A negative weight is rejected in the constructor, the setter, and the Edit option.
- [x] `is_overweight()` is written only once, in `Pallet`.
- [x] Each subclass `__init__` starts with `super().__init__(...)`.
- [x] `print(pallet)` uses each class’s own `__str__`.
- [x] The List loop has no `if` checking the pallet type.
- [x] Only `MemoryPalletDAO` touches the dictionary.
- [x] Every method uses only `self` and its arguments, nothing from the ether.
- [x] Find, Edit and Remove handle an unknown ID without crashing.
- [x] A `FilePalletDAO` could be added later without editing the controller.
- [x] The README answers all four questions.

**Stretch goal:** write a `FilePalletDAO` that saves pallets to a text or JSON file, then swap it in by changing one line where the controller is created.

When you’re done, bring the code, the README and your lookup list to Claude for a review against this checklist.
