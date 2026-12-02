# -*- encoding: utf-8 -*-
"""
@File      :    AmorLib/__init__.py
@Author    :    lianqingyuYuri恋倾雨
@Contact   :    None
@License   :    AGPLv3
@Copyright :    (C) 2026 AmorLib
@Desc      :    None
"""

__version__ = "2.2.0"

STRING_ROW = list[str] | tuple[str, ...]
import platform

is_windows = platform.system() == "Windows"

from .base import Registerable
from .cfg import IniConfig
from .custom import (
    delConsoleSwitchByBotHash,
    delCustomReplyByBotHash,
    delHelpDocByBotHash,
    getConsoleSwitchByHash,
    has_NativeGUI,
    initCustom,
    readConsoleSwitchByBotHash,
    readCustom,
    readCustomByBotHash,
    readCustomReplyByBotHash,
    readHelpDocByBotHash,
    releaseDir,
    saveConsoleSwitchByBotHash,
    saveCustom,
    saveCustomByBotHash,
    saveCustomReplyByBotHash,
    saveHelpDocByBotHash,
    setConsoleSwitchByBotHash,
    setCustomReplyByBotHash,
    setHelpDocByBotHash,
)
from .db import DataBase, execute
from .filter import Entry, HandlerFilter, Registry
from .msg import MsgEvent
from .router import FsmRouter, PriorityRouter, UniqueRouter
