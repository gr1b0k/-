# -*- coding: utf-8 -*-
"""Стартовый баннер FSociety (синий ASCII)."""

from __future__ import annotations

import sys

from colorama import Fore, Style


def _ensure_utf8_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


# Только ASCII: # : . * @ — «синие символы» в консоли
FSOCIETY_ART = r"""
  ######::  ######::   ####::  ::::  ::  ######:: ####::   ####::
  #    #::  #    #::  #  #::   ##::  #::  #    #::#  #::  #    #::
  #    #::  ##### ::  #  #::    #::  #::  #### :: ####::   #### ::
  #    #::  #    #::  #  #::    #::  #::  #    #::# #::       #::
  #    #::  ######::   ####::  ####:: ##::  ######::#  #::  ####::
""".strip("\n").splitlines()


def print_startup_banner(version: str) -> None:
    _ensure_utf8_stdout()
    reset = Style.RESET_ALL
    shades = (
        Fore.BLUE + Style.BRIGHT,
        Fore.CYAN + Style.BRIGHT,
        Fore.LIGHTCYAN_EX + Style.BRIGHT,
    )

    for row, line in enumerate(FSOCIETY_ART):
        color = shades[row % len(shades)]
        try:
            print(f"{color}{line}{reset}")
        except UnicodeEncodeError:
            print(f"{color}{line.encode('ascii', 'replace').decode()}{reset}")

    bar = (":.:*#@" * 12)[:52]
    print(f"{Fore.CYAN + Style.BRIGHT}{bar}{reset}")
    print(f"{Fore.BLUE + Style.BRIGHT}   F S O C I E T Y   ·   S E L L E R{reset}")
    print(f"{Fore.CYAN + Style.BRIGHT}{bar}{reset}")
    print(f"{Fore.LIGHTCYAN_EX + Style.BRIGHT}v{version}{reset}\n")
