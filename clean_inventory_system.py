# clean_inventory_system.py
"""
Cleaned inventory system for Lab 5 (PESIUG24AM815).
Fixes:
 - Replaced mutable default argument
 - Removed bare except
 - Removed eval usage
 - Added input validation
 - Configured logging and used f-strings
 - Used 'with open(..., encoding="utf-8")'
 - Function names follow snake_case
 - Added docstrings and custom InventoryError
 - Replaced deprecated utcnow() with datetime.now(UTC)
"""

from __future__ import annotations
import json
import logging
from datetime import datetime, UTC
from typing import Dict, List, Optional

# Configure module-level logger
logger = logging.getLogger("inventory_system")
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
logger.setLevel(logging.INFO)


class InventoryError(Exception):
    """Custom exception type for inventory operations."""


class Inventory:
    """Inventory container mapping item names to non-negative integer quantities."""

    def __init__(self, initial: Optional[Dict[str, int]] = None) -> None:
        """
        Initialize the inventory.

        :param initial: Optional dict mapping item->quantity (must be int >= 0)
        """
        if initial is None:
            initial = {}
        self._stock: Dict[str, int] = {}
        for k, v in initial.items():
            if not isinstance(k, str):
                raise InventoryError("Item names must be strings.")
            if not isinstance(v, int) or v < 0:
                raise InventoryError("Quantities must be non-negative integers.")
            self._stock[k] = v

    def add_item(self, item: str, qty: int, logs: Optional[List[str]] = None) -> None:
        """
        Add `qty` units of `item`. If logs is provided, append a textual log entry.
        Raises InventoryError for invalid inputs.
        """
        if not isinstance(item, str) or not item:
            raise InventoryError("item must be a non-empty string")
        if not isinstance(qty, int):
            raise InventoryError("qty must be an integer")
        if qty < 0:
            raise InventoryError("qty must be non-negative")

        self._stock[item] = self._stock.get(item, 0) + qty
        message = f"{datetime.now(UTC).isoformat()} - Added {qty} x {item}"
        logger.info(message)
        if logs is not None:
            logs.append(message)

    def remove_item(self, item: str, qty: int) -> None:
        """
        Remove qty units of item. If qty >= current quantity, remove the item entirely.
        Raises InventoryError on invalid inputs or missing item.
        """
        if not isinstance(item, str) or not item:
            raise InventoryError("item must be a non-empty string")
        if not isinstance(qty, int):
            raise InventoryError("qty must be an integer")
        if qty <= 0:
            raise InventoryError("qty must be positive")

        current = self._stock.get(item)
        if current is None:
            raise InventoryError(f"Item '{item}' not found")

        if qty >= current:
            del self._stock[item]
            logger.info(f"{datetime.now(UTC).isoformat()} - Removed all of {item}")
        else:
            self._stock[item] = current - qty
            logger.info(f"{datetime.now(UTC).isoformat()} - Removed {qty} of {item}")

    def get_qty(self, item: str) -> int:
        """Return quantity of item (0 if not present)."""
        if not isinstance(item, str) or not item:
            raise InventoryError("item must be a non-empty string")
        return self._stock.get(item, 0)

    def check_low_items(self, threshold: int = 5) -> List[str]:
        """
        Return list of items with quantity below threshold.
        Threshold must be non-negative integer.
        """
        if not isinstance(threshold, int) or threshold < 0:
            raise InventoryError("threshold must be a non-negative integer")
        return [name for name, qty in self._stock.items() if qty < threshold]

    def save(self, file_path: str = "inventory.json") -> None:
        """
        Save inventory to a JSON file using utf-8 encoding.
        Raises OSError / InventoryError on failure.
        """
        if not isinstance(file_path, str) or not file_path:
            raise InventoryError("file_path must be a non-empty string")
        try:
            with open(file_path, "w", encoding="utf-8") as fh:
                json.dump(self._stock, fh, ensure_ascii=False, indent=2)
            logger.info(f"Saved inventory to {file_path}")
        except (OSError, IOError) as exc:
            logger.exception("Failed to save inventory")
            raise

    def load(self, file_path: str = "inventory.json") -> None:
        """
        Load inventory from JSON file. Replaces current inventory contents.
        If file not found, inventory becomes empty.
        """
        if not isinstance(file_path, str) or not file_path:
            raise InventoryError("file_path must be a non-empty string")
        try:
            with open(file_path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
        except FileNotFoundError:
            logger.warning("Inventory file %s not found — starting empty", file_path)
            self._stock = {}
            return
        except json.JSONDecodeError as exc:
            logger.exception("Invalid JSON in inventory file")
            raise InventoryError("Invalid inventory file format") from exc

        if not isinstance(data, dict):
            raise InventoryError("Inventory file does not contain a mapping")

        validated: Dict[str, int] = {}
        for k, v in data.items():
            if not isinstance(k, str) or not isinstance(v, int) or v < 0:
                raise InventoryError("Invalid data in inventory file")
            validated[k] = v

        self._stock = validated
        logger.info("Loaded inventory from %s", file_path)

    def print_report(self) -> None:
        """Log a simple report of inventory contents."""
        logger.info("Inventory Report:")
        for name, qty in sorted(self._stock.items()):
            logger.info(f"{name} -> {qty}")


def main() -> None:
    """Simple demonstration of inventory usage. For lab use, import Inventory instead."""
    inv = Inventory()
    logs: List[str] = []

    # Valid add
    inv.add_item("apple", 10, logs=logs)

    # Invalid adds should be handled by exceptions, not crash the program
    try:
        inv.add_item("banana", -2, logs=logs)
    except InventoryError as exc:
        logger.warning("Ignored invalid add: %s", exc)

    try:
        inv.add_item(123, 10)  # invalid item name type
    except InventoryError as exc:
        logger.warning("Ignored invalid add: %s", exc)

    try:
        inv.remove_item("apple", 3)
    except InventoryError as exc:
        logger.warning("Remove failed: %s", exc)

    try:
        inv.remove_item("orange", 1)
    except InventoryError as exc:
        logger.warning("Remove failed (likely missing): %s", exc)

    logger.info("Apple stock: %d", inv.get_qty("apple"))
    logger.info("Low items: %s", inv.check_low_items())

    # Save/load demonstration
    inv.save()
    inv.load()
    inv.print_report()


if __name__ == "__main__":
    main()
