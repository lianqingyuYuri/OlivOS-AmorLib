# -*- encoding: utf-8 -*-
"""
@File      :    AmorLib/custom.py
@Author    :    lianqingyuYuri恋倾雨
@Contact   :    xinghu2408@foxmail.com
@License   :    AGPLv3
@Copyright :    (C) 2026 AmorLib
@Desc      :    None
"""

import copy
import json
import os

import OlivaDiceCore  # type: ignore

try:
    import OlivaDiceNativeGUI  # type: ignore

    has_NativeGUI = True
except ImportError:
    has_NativeGUI = False


def releaseDir(dir_path):
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)


def initCustom(Plugin, Proc, templateName="default"):
    releaseDir(Plugin.config.dataDirRoot)
    # 全局配置项模板载入
    if "unity" not in Plugin.custom.dictConsoleSwitchTemplate:
        Plugin.custom.dictConsoleSwitchTemplate["unity"] = {}
        Plugin.custom.dictConsoleSwitchTemplate["unity"] = copy.deepcopy(Plugin.custom.dictConsoleSwitchTemplate[templateName])
    releaseDir(Plugin.config.dataDirRoot + "/unity")
    # 全局配置项载入
    Plugin.custom.dictConsoleSwitch["unity"] = {}
    Plugin.custom.dictConsoleSwitch["unity"] = copy.deepcopy(Plugin.custom.dictConsoleSwitchTemplate[templateName])
    customBotDir = Plugin.config.dataDirRoot + "/" + "unity"
    switchFile = "switch.json"
    switchPath = customBotDir + "/" + switchFile
    try:
        with open(switchPath, "r", encoding="utf-8") as switchPath_f:
            switch_this = json.loads(switchPath_f.read())
            Plugin.custom.dictConsoleSwitch["unity"].update(switch_this)
    except:
        pass
    # bot 自定义载入
    for bot_hash in Proc.Proc_data["bot_info_dict"]:
        releaseDir(Plugin.config.dataDirRoot + "/" + bot_hash)
        # 模板回复词载入
        Plugin.custom.dictStrCustom[bot_hash] = {}
        Plugin.custom.dictStrCustom[bot_hash] = copy.deepcopy(Plugin.custom.dictStrCustomTemplate[templateName])
        # 模板帮助文档载入
        Plugin.custom.dictHelpDoc[bot_hash] = {}
        Plugin.custom.dictHelpDoc[bot_hash] = copy.deepcopy(Plugin.custom.dictHelpDocTemplate[templateName])
        # 模板配置项载入
        Plugin.custom.dictConsoleSwitch[bot_hash] = {}
        Plugin.custom.dictConsoleSwitch[bot_hash] = copy.deepcopy(Plugin.custom.dictConsoleSwitchTemplate[templateName])
        # 自定义回复词载入
        customBotDir = Plugin.config.dataDirRoot + "/" + bot_hash
        customReplyFile = "customReply.json"
        customReplyPath = customBotDir + "/" + customReplyFile
        try:
            with open(customReplyPath, "r", encoding="utf-8") as customReplyPath_f:
                Plugin.custom.dictStrCustomUpdate[bot_hash] = json.loads(customReplyPath_f.read())
                Plugin.custom.dictStrCustom[bot_hash].update(Plugin.custom.dictStrCustomUpdate[bot_hash])
        except:
            pass
        # 本地help文档载入
        helpDocFile = "helpdoc.json"
        helpDocPath = customBotDir + "/" + helpDocFile
        try:
            with open(helpDocPath, "r", encoding="utf-8") as helpDocPath_f:
                helpDoc_this = json.loads(helpDocPath_f.read())
                Plugin.custom.dictHelpDoc[bot_hash].update(helpDoc_this)
        except:
            pass
        # 本地配置项载入
        switchFile = "switch.json"
        switchPath = customBotDir + "/" + switchFile
        try:
            with open(switchPath, "r", encoding="utf-8") as switchPath_f:
                switch_this = json.loads(switchPath_f.read())
                Plugin.custom.dictConsoleSwitch[bot_hash].update(switch_this)
        except:
            pass
    OlivaDiceCore.msgCustom.dictStrConst.update(Plugin.custom.dictStrConst)
    OlivaDiceCore.msgCustom.dictGValue.update(Plugin.custom.dictGValue)


def readCustom(Plugin, Proc):
    for bot_hash in Proc.Proc_data["bot_info_dict"]:
        readCustomByBotHash(Plugin, bot_hash)
    readConsoleSwitchByBotHash(Plugin, "unity")


def readCustomByBotHash(Plugin, bot_hash):
    releaseDir(Plugin.config.dataDirRoot + "/" + bot_hash)
    readCustomReplyByBotHash(Plugin, bot_hash)
    readHelpDocByBotHash(Plugin, bot_hash)
    readConsoleSwitchByBotHash(Plugin, bot_hash)


def saveCustom(Plugin, Proc):
    for bot_hash in Proc.Proc_data["bot_info_dict"]:
        saveCustomByBotHash(Plugin, bot_hash)
    saveConsoleSwitchByBotHash(Plugin, "unity")


def saveCustomByBotHash(Plugin, bot_hash):
    releaseDir(Plugin.config.dataDirRoot + "/" + bot_hash)
    saveCustomReplyByBotHash(Plugin, bot_hash)
    saveHelpDocByBotHash(Plugin, bot_hash)
    saveConsoleSwitchByBotHash(Plugin, bot_hash)


# region custom reply
def setCustomReplyByBotHash(Plugin, bot_hash, customReplyKey, customReplyVal):
    # 应用重定向逻辑
    redirected_bot_hash = OlivaDiceCore.userConfig.getRedirectedBotHash(bot_hash)

    if redirected_bot_hash not in Plugin.custom.dictStrCustomUpdate:
        Plugin.custom.dictStrCustomUpdate[redirected_bot_hash] = {}
    Plugin.custom.dictStrCustomUpdate[redirected_bot_hash][customReplyKey] = customReplyVal
    Plugin.custom.dictStrCustom[redirected_bot_hash].update(Plugin.custom.dictStrCustomUpdate[redirected_bot_hash])
    saveCustomReplyByBotHash(Plugin, redirected_bot_hash)


def delCustomReplyByBotHash(Plugin, bot_hash, customReplyKey):
    # 应用重定向逻辑
    redirected_bot_hash = OlivaDiceCore.userConfig.getRedirectedBotHash(bot_hash)

    if redirected_bot_hash not in Plugin.custom.dictStrCustomUpdate:
        Plugin.custom.dictStrCustomUpdate[redirected_bot_hash] = {}
    if customReplyKey in Plugin.custom.dictStrCustomUpdate[redirected_bot_hash]:
        Plugin.custom.dictStrCustomUpdate[redirected_bot_hash].pop(customReplyKey)
        Plugin.custom.dictStrCustom[redirected_bot_hash].update(Plugin.custom.dictStrCustomUpdate[redirected_bot_hash])
    saveCustomReplyByBotHash(Plugin, redirected_bot_hash)


def readCustomReplyByBotHash(Plugin, bot_hash):
    # 自定义回复词载入
    customBotDir = Plugin.config.dataDirRoot + "/" + bot_hash
    customReplyFile = "customReply.json"
    customReplyPath = customBotDir + "/" + customReplyFile
    try:
        with open(customReplyPath, "r", encoding="utf-8") as customReplyPath_f:
            Plugin.custom.dictStrCustomUpdate[bot_hash].update(json.loads(customReplyPath_f.read()))
            Plugin.custom.dictStrCustom[bot_hash].update(Plugin.custom.dictStrCustomUpdate[bot_hash])
    except:
        pass


def saveCustomReplyByBotHash(Plugin, bot_hash):
    # 自定义回复词保存
    customBotDir = Plugin.config.dataDirRoot + "/" + bot_hash
    customReplyFile = "customReply.json"
    customReplyPath = customBotDir + "/" + customReplyFile
    if bot_hash not in Plugin.custom.dictStrCustomUpdate:
        Plugin.custom.dictStrCustomUpdate[bot_hash] = {}
    with open(customReplyPath, "w", encoding="utf-8") as customReplyPath_f:
        customReplyPath_f.write(json.dumps(Plugin.custom.dictStrCustomUpdate[bot_hash], ensure_ascii=False, indent=4))


# endregion


# region help doc
def setHelpDocByBotHash(Plugin, bot_hash, helpdocKey, helpdocVal):
    # 应用重定向逻辑
    redirected_bot_hash = OlivaDiceCore.userConfig.getRedirectedBotHash(bot_hash)

    if redirected_bot_hash not in OlivaDiceCore.helpDocData.dictHelpDoc:
        OlivaDiceCore.helpDocData.dictHelpDoc[redirected_bot_hash] = {}
    Plugin.custom.dictHelpDoc[redirected_bot_hash][helpdocKey] = helpdocVal
    OlivaDiceCore.helpDocData.dictHelpDoc[redirected_bot_hash].update(Plugin.custom.dictHelpDoc[redirected_bot_hash])
    saveHelpDocByBotHash(Plugin, redirected_bot_hash)


def delHelpDocByBotHash(Plugin, bot_hash, helpdocKey):
    # 应用重定向逻辑
    redirected_bot_hash = OlivaDiceCore.userConfig.getRedirectedBotHash(bot_hash)

    if redirected_bot_hash not in OlivaDiceCore.helpDocData.dictHelpDoc:
        OlivaDiceCore.helpDocData.dictHelpDoc[redirected_bot_hash] = {}
    if helpdocKey in OlivaDiceCore.helpDocData.dictHelpDoc[redirected_bot_hash]:
        Plugin.custom.dictHelpDoc[redirected_bot_hash].pop(helpdocKey)
        OlivaDiceCore.helpDocData.dictHelpDoc[redirected_bot_hash].pop(helpdocKey)
    saveHelpDocByBotHash(Plugin, redirected_bot_hash)


def readHelpDocByBotHash(Plugin, bot_hash):
    # 本地help文档载入
    customBotDir = Plugin.config.dataDirRoot + "/" + bot_hash
    helpDocFile = "helpdoc.json"
    helpDocPath = customBotDir + "/" + helpDocFile
    try:
        with open(helpDocPath, "r", encoding="utf-8") as helpDocPath_f:
            helpDoc_this = json.loads(helpDocPath_f.read())
            Plugin.custom.dictHelpDoc[bot_hash].update(helpDoc_this)
    except:
        pass
    OlivaDiceCore.helpDocData.dictHelpDoc[bot_hash].update(Plugin.custom.dictHelpDoc[bot_hash])


def saveHelpDocByBotHash(Plugin, bot_hash):
    # 本地help文档保存
    customBotDir = Plugin.config.dataDirRoot + "/" + bot_hash
    helpDocFile = "helpdoc.json"
    helpDocPath = customBotDir + "/" + helpDocFile
    if bot_hash not in Plugin.custom.dictHelpDoc:
        Plugin.custom.dictHelpDoc[bot_hash] = {}
    with open(helpDocPath, "w", encoding="utf-8") as helpDocPath_f:
        helpDocPath_f.write(json.dumps(Plugin.custom.dictHelpDoc[bot_hash], ensure_ascii=False, indent=4))


# endregion


# region console switch
def getConsoleSwitchByHash(Plugin, switchKey, bot_hash="unity"):
    tmp_res = None
    if bot_hash in Plugin.custom.dictConsoleSwitch:
        if switchKey in Plugin.custom.dictConsoleSwitch[bot_hash]:
            tmp_res = Plugin.custom.dictConsoleSwitch[bot_hash][switchKey]
    return tmp_res


def setConsoleSwitchByBotHash(Plugin, bot_hash, switchKey, switchVal):
    # 应用重定向逻辑
    redirected_bot_hash = OlivaDiceCore.userConfig.getRedirectedBotHash(bot_hash)

    if redirected_bot_hash not in Plugin.custom.dictConsoleSwitch:
        Plugin.custom.dictConsoleSwitch[redirected_bot_hash] = {}
    Plugin.custom.dictConsoleSwitch[redirected_bot_hash][switchKey] = switchVal
    Plugin.custom.dictConsoleSwitch[redirected_bot_hash].update(Plugin.custom.dictConsoleSwitch[redirected_bot_hash])
    saveConsoleSwitchByBotHash(Plugin, redirected_bot_hash)


def delConsoleSwitchByBotHash(Plugin, bot_hash, switchKey):
    # 应用重定向逻辑
    redirected_bot_hash = OlivaDiceCore.userConfig.getRedirectedBotHash(bot_hash)

    if redirected_bot_hash not in Plugin.custom.dictConsoleSwitch:
        Plugin.custom.dictConsoleSwitch[redirected_bot_hash] = {}
    if switchKey in Plugin.custom.dictConsoleSwitch[redirected_bot_hash]:
        Plugin.custom.dictConsoleSwitch[redirected_bot_hash].pop(switchKey)
        Plugin.custom.dictConsoleSwitch[redirected_bot_hash].update(Plugin.custom.dictConsoleSwitch[redirected_bot_hash])
    saveConsoleSwitchByBotHash(Plugin, redirected_bot_hash)


def readConsoleSwitchByBotHash(Plugin, bot_hash):
    # 本地配置项载入
    customBotDir = Plugin.config.dataDirRoot + "/" + bot_hash
    switchFile = "switch.json"
    switchPath = customBotDir + "/" + switchFile
    try:
        with open(switchPath, "r", encoding="utf-8") as switchPath_f:
            switch_this = json.loads(switchPath_f.read())
            Plugin.custom.dictConsoleSwitch[bot_hash].update(switch_this)
    except:
        pass


def saveConsoleSwitchByBotHash(Plugin, bot_hash):
    # 本地配置项保存
    customBotDir = Plugin.config.dataDirRoot + "/" + bot_hash
    switchFile = "switch.json"
    switchPath = customBotDir + "/" + switchFile
    if bot_hash not in Plugin.custom.dictConsoleSwitch:
        Plugin.custom.dictConsoleSwitch[bot_hash] = {}
    with open(switchPath, "w", encoding="utf-8") as switchPath_f:
        switchPath_f.write(json.dumps(Plugin.custom.dictConsoleSwitch[bot_hash], ensure_ascii=False, indent=4))


# endregion
