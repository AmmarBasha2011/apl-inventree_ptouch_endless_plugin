"""مولّد تلقائياً — مكتبة inventree_ptouch_endless_plugin لـ APL.

مكتبة inventree_ptouch_endless للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inventree_ptouch_endless، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INVENTREE_PTOUCH_ENDLESS_PLUGIN_FUNCS = {
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باج_أساس_باج": "inventree_ptouch_endless.labelprinterkit.page.BasePage",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باج_باج": "inventree_ptouch_endless.labelprinterkit.page.Page",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باج_باج_فروم_يماج": "inventree_ptouch_endless.labelprinterkit.page.Page.from_image",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باج_بيتماب_إلى_يماج": "inventree_ptouch_endless.labelprinterkit.page.bitmap_to_image",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باج_يماج_إلى_بيتماب": "inventree_ptouch_endless.labelprinterkit.page.image_to_bitmap",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_أساس_باكيند": "inventree_ptouch_endless.labelprinterkit.backends.BaseBackend",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_بلويتوث_BT_سيريال_باكيند": "inventree_ptouch_endless.labelprinterkit.backends.bluetooth.BTSerialBackend",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_بلويتوث_BT_سيريال_باكيند_اقرأ": "inventree_ptouch_endless.labelprinterkit.backends.bluetooth.BTSerialBackend.read",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_بلويتوث_BT_سيريال_باكيند_اكتب": "inventree_ptouch_endless.labelprinterkit.backends.bluetooth.BTSerialBackend.write",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_بي_ديريكتيونال_باكيند": "inventree_ptouch_endless.labelprinterkit.backends.BiDirectionalBackend",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_بي_ديريكتيونال_باكيند_اقرأ": "inventree_ptouch_endless.labelprinterkit.backends.BiDirectionalBackend.read",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_نيتورك_TCP_باكيند": "inventree_ptouch_endless.labelprinterkit.backends.network.TCPBackend",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_نيتورك_TCP_باكيند_اكتب": "inventree_ptouch_endless.labelprinterkit.backends.network.TCPBackend.write",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_نيتورك_نيتورك_باكيند": "inventree_ptouch_endless.labelprinterkit.backends.network.NetworkBackend",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_نيتورك_نيتورك_باكيند_جلب_ستاتوس": "inventree_ptouch_endless.labelprinterkit.backends.network.NetworkBackend.get_status",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_وسب_بي_USB_باكيند": "inventree_ptouch_endless.labelprinterkit.backends.usb.PyUSBBackend",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_وسب_بي_USB_باكيند_اقرأ": "inventree_ptouch_endless.labelprinterkit.backends.usb.PyUSBBackend.read",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_وسب_بي_USB_باكيند_اكتب": "inventree_ptouch_endless.labelprinterkit.backends.usb.PyUSBBackend.write",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_وسب_بي_USB_باكيند_هل_وسب_برينتير": "inventree_ptouch_endless.labelprinterkit.backends.usb.PyUSBBackend.is_usb_printer",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_وني_ديريكتيونال_باكيند": "inventree_ptouch_endless.labelprinterkit.backends.UniDirectionalBackend",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_باكيندس_وني_ديريكتيونال_باكيند_اكتب": "inventree_ptouch_endless.labelprinterkit.backends.UniDirectionalBackend.write",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_جوب_جوب": "inventree_ptouch_endless.labelprinterkit.job.Job",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_جوب_جوب_أضف_باج": "inventree_ptouch_endless.labelprinterkit.job.Job.add_page",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_ادفانسيد_نمط_سيتينجس": "inventree_ptouch_endless.labelprinterkit.constants.AdvancedModeSettings",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_تاب_كولور": "inventree_ptouch_endless.labelprinterkit.constants.TapeColor",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_تاب_معلومات": "inventree_ptouch_endless.labelprinterkit.constants.TapeInfo",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_خطأ_كوديس": "inventree_ptouch_endless.labelprinterkit.constants.ErrorCodes",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_ريسولوتيون": "inventree_ptouch_endless.labelprinterkit.constants.Resolution",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_ستاتوس_كوديس": "inventree_ptouch_endless.labelprinterkit.constants.StatusCodes",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_فارياوس_موديس_سيتينجس": "inventree_ptouch_endless.labelprinterkit.constants.VariousModesSettings",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_ميديا": "inventree_ptouch_endless.labelprinterkit.constants.Media",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_ميديا_جلب_ميديا": "inventree_ptouch_endless.labelprinterkit.constants.Media.get_media",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_ميديا_نوع": "inventree_ptouch_endless.labelprinterkit.constants.MediaType",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_نص_كولور": "inventree_ptouch_endless.labelprinterkit.constants.TextColor",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_كونستانتس_نوتيفيكاتيون_كوديس": "inventree_ptouch_endless.labelprinterkit.constants.NotificationCodes",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_QR_كود": "inventree_ptouch_endless.labelprinterkit.label.QRCode",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_QR_كود_ريندير": "inventree_ptouch_endless.labelprinterkit.label.QRCode.render",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_بادينج": "inventree_ptouch_endless.labelprinterkit.label.Padding",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_بوكس": "inventree_ptouch_endless.labelprinterkit.label.Box",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_بوكس_ريندير": "inventree_ptouch_endless.labelprinterkit.label.Box.render",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_علم": "inventree_ptouch_endless.labelprinterkit.label.Flag",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_عنصر": "inventree_ptouch_endless.labelprinterkit.label.Item",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_عنصر_ريندير": "inventree_ptouch_endless.labelprinterkit.label.Item.render",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_كروب": "inventree_ptouch_endless.labelprinterkit.label.crop",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_لابيل": "inventree_ptouch_endless.labelprinterkit.label.Label",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_نص": "inventree_ptouch_endless.labelprinterkit.label.Text",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_نص_ريندير": "inventree_ptouch_endless.labelprinterkit.label.Text.render",
}

INVENTREE_PTOUCH_ENDLESS_PLUGIN_CONSTS = {
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_ERROR_كوريكت_H": "inventree_ptouch_endless.labelprinterkit.label.ERROR_CORRECT_H",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_ERROR_كوريكت_L": "inventree_ptouch_endless.labelprinterkit.label.ERROR_CORRECT_L",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_ERROR_كوريكت_M": "inventree_ptouch_endless.labelprinterkit.label.ERROR_CORRECT_M",
    "ينفينتري_بتاوتش_يندليس_لابيلبرينتيركيت_لابيل_ERROR_كوريكت_Q": "inventree_ptouch_endless.labelprinterkit.label.ERROR_CORRECT_Q",
}

IMPORT_MODULES = ['inventree_ptouch_endless', 'inventree_ptouch_endless.labelprinterkit.backends', 'inventree_ptouch_endless.labelprinterkit.backends.bluetooth', 'inventree_ptouch_endless.labelprinterkit.backends.network', 'inventree_ptouch_endless.labelprinterkit.backends.usb', 'inventree_ptouch_endless.labelprinterkit.constants', 'inventree_ptouch_endless.labelprinterkit.job', 'inventree_ptouch_endless.labelprinterkit.label', 'inventree_ptouch_endless.labelprinterkit.page']
IMPORT_CHECK = r"(?<![\w.])(?:inventree_ptouch_endless)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INVENTREE_PTOUCH_ENDLESS_PLUGIN_HELP = [
    "# inventree_ptouch_endless_plugin - مكتبة inventree_ptouch_endless للغة APL",
]

_INVENTREE_PTOUCH_ENDLESS_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inventree_ptouch_endless_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INVENTREE_PTOUCH_ENDLESS_PLUGIN_CONSTS:
        return INVENTREE_PTOUCH_ENDLESS_PLUGIN_CONSTS[word]
    if word in INVENTREE_PTOUCH_ENDLESS_PLUGIN_FUNCS:
        return INVENTREE_PTOUCH_ENDLESS_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INVENTREE_PTOUCH_ENDLESS_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INVENTREE_PTOUCH_ENDLESS_PLUGIN_TOKEN.sub(_inventree_ptouch_endless_plugin_replace, text)
