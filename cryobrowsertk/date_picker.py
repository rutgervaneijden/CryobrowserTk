import tkinter as tk
from calendar import Calendar, day_abbr, month_name
from collections.abc import Callable
from datetime import date
from tkinter import ttk


class DatePicker(ttk.Frame):
    weeks = 6

    def __init__(self, master: tk.Misc, latest: date, on_select: Callable[[], None]):
        super().__init__(master)
        self.latest = latest
        self.selected = latest
        self._on_select = on_select
        self._year = latest.year
        self._month = latest.month
        self._days = []

        palette = tk.Listbox(self)
        self._background = palette['background']
        self._foreground = palette['foreground']
        self._dimmed = palette['disabledforeground']
        self._select_background = palette['selectbackground']
        self._select_foreground = palette['selectforeground']
        palette.destroy()

        self._build_header()
        self._build_grid()
        self._show_month()

    def select(self, day: date):
        if day > self.latest:
            return
        self.selected = day
        self._year = day.year
        self._month = day.month
        self._show_month()
        self._on_select()

    def _build_header(self):
        header = ttk.Frame(self)
        header.pack(fill='x', pady=(0, 6))
        self._title = ttk.Label(header, anchor='center')
        for text, months, side in (('«', -12, 'left'), ('‹', -1, 'left'), ('»', 12, 'right'), ('›', 1, 'right')):
            ttk.Button(
                header, text=text, width=-2,
                command=lambda months=months: self._move(months)).pack(side=side)
        self._title.pack(fill='x', expand=True)

    def _build_grid(self):
        grid = tk.Frame(self, background=self._background, padx=4, pady=4)
        grid.pack(fill='x')
        for column in range(8):
            grid.columnconfigure(column, weight=1, uniform='day')
        for column, name in enumerate(day_abbr, 1):
            self._cell(grid, 0, column).configure(text=name, foreground=self._dimmed)
        self._week_numbers = [self._cell(grid, row, 0) for row in range(1, self.weeks + 1)]
        for label in self._week_numbers:
            label.configure(foreground=self._dimmed)
        self._cells = [
            self._cell(grid, row, column) for row in range(1, self.weeks + 1) for column in range(1, 8)]
        for index, cell in enumerate(self._cells):
            cell.bind('<Button-1>', lambda _event, index=index: self.select(self._days[index]))

    def _cell(self, grid: tk.Frame, row: int, column: int) -> tk.Label:
        cell = tk.Label(grid, width=3, pady=2, background=self._background)
        cell.grid(row=row, column=column, sticky='nsew')
        return cell

    def _move(self, months: int):
        year, month = divmod(self._year * 12 + self._month - 1 + months, 12)
        latest = self.latest.year, self.latest.month
        self._year, self._month = min((max(year, 1900), month + 1), latest)
        self._show_month()

    def _show_month(self):
        self._title.configure(text=f'{month_name[self._month]} {self._year}')
        first = next(Calendar().itermonthdates(self._year, self._month)).toordinal()
        self._days = [date.fromordinal(first + offset) for offset in range(self.weeks * 7)]
        for row, label in enumerate(self._week_numbers):
            label.configure(text=self._days[row * 7].isocalendar().week)
        for day, cell in zip(self._days, self._cells):
            selected = day == self.selected
            available = day.month == self._month and day <= self.latest
            normal = self._foreground if available else self._dimmed
            cell.configure(
                text=day.day,
                background=self._select_background if selected else self._background,
                foreground=self._select_foreground if selected else normal)
