"""مولّد تلقائياً — مكتبة xianyu_mcp لـ APL.

مكتبة xianyu_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xianyu_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XIANYU_MCP_FUNCS = {
    "كسيانيو_مكب_إعداد_جلب_سيتينجس": "xianyu_mcp.config.get_settings",
    "كسيانيو_مكب_إعداد_سيتينجس": "xianyu_mcp.config.Settings",
    "كسيانيو_مكب_تسجيل_جلب_لوجير": "xianyu_mcp.logging.get_logger",
    "كسيانيو_مكب_تسجيل_سيتوب_تسجيل": "xianyu_mcp.logging.setup_logging",
    "كسيانيو_مكب_تسجيل_ينيت_تسجيل": "xianyu_mcp.logging.init_logging",
    "كسيانيو_مكب_كونستانتس_جلب_سيليكتورس": "xianyu_mcp.constants.get_selectors",
    "كسيانيو_مكب_مكب_تولس_اكاونت_تولس_تشيك_لوجين_ستاتوس": "xianyu_mcp.mcp.tools.account_tools.check_login_status",
    "كسيانيو_مكب_مكب_تولس_اكاونت_تولس_تشيك_لوجين_سكان_نتيجة": "xianyu_mcp.mcp.tools.account_tools.check_login_scan_result",
    "كسيانيو_مكب_مكب_تولس_اكاونت_تولس_جلب_لوجين_قركود": "xianyu_mcp.mcp.tools.account_tools.get_login_qrcode",
    "كسيانيو_مكب_مكب_تولس_اكاونت_تولس_لوجاوت": "xianyu_mcp.mcp.tools.account_tools.logout",
    "كسيانيو_مكب_مكب_تولس_جودس_تولس_أضف_فافوريت": "xianyu_mcp.mcp.tools.goods_tools.add_favorite",
    "كسيانيو_مكب_مكب_تولس_جودس_تولس_احذف_فافوريت": "xianyu_mcp.mcp.tools.goods_tools.remove_favorite",
    "كسيانيو_مكب_مكب_تولس_جودس_تولس_جلب_جودس_ديتيل": "xianyu_mcp.mcp.tools.goods_tools.get_goods_detail",
    "كسيانيو_مكب_مكب_تولس_جودس_تولس_جلب_فافوريتيس": "xianyu_mcp.mcp.tools.goods_tools.get_favorites",
    "كسيانيو_مكب_مكب_تولس_جودس_تولس_جلب_هوم_جودس": "xianyu_mcp.mcp.tools.goods_tools.get_home_goods",
    "كسيانيو_مكب_مكب_تولس_جودس_تولس_سيرتش_جودس": "xianyu_mcp.mcp.tools.goods_tools.search_goods",
    "كسيانيو_مكب_مكب_تولس_جودس_تولس_يكستراكت_عنصر_يد": "xianyu_mcp.mcp.tools.goods_tools.extract_item_id",
    "كسيانيو_مكب_مكب_تولس_ديبوج_تولس_سكرينشوت": "xianyu_mcp.mcp.tools.debug_tools.screenshot",
    "كسيانيو_مكب_مكب_تولس_سال_تولس_احذف_جودس": "xianyu_mcp.mcp.tools.sale_tools.delete_goods",
    "كسيانيو_مكب_مكب_تولس_سال_تولس_بوبليش_جودس": "xianyu_mcp.mcp.tools.sale_tools.publish_goods",
    "كسيانيو_مكب_مكب_تولس_سال_تولس_جلب_مي_جودس": "xianyu_mcp.mcp.tools.sale_tools.get_my_goods",
    "كسيانيو_مكب_مكب_تولس_سال_تولس_خذ_دون_جودس": "xianyu_mcp.mcp.tools.sale_tools.take_down_goods",
    "كسيانيو_مكب_مكب_تولس_سيلير_تولس_جلب_سيلير_بروفيل": "xianyu_mcp.mcp.tools.seller_tools.get_seller_profile",
    "كسيانيو_مكب_مكب_تولس_ي_تولس_بويلد_اناليسيس_برومبت": "xianyu_mcp.mcp.tools.ai_tools.build_analysis_prompt",
    "كسيانيو_مكب_يرورس_بروسير_خطأ": "xianyu_mcp.errors.BrowserError",
    "كسيانيو_مكب_يرورس_خطأ_كود": "xianyu_mcp.errors.ErrorCode",
    "كسيانيو_مكب_يرورس_كسيانيو_MCP_خطأ": "xianyu_mcp.errors.XianyuMCPError",
    "كسيانيو_مكب_يرورس_لوجين_خطأ": "xianyu_mcp.errors.LoginError",
    "كسيانيو_مكب_يرورس_وبيراتيون_خطأ": "xianyu_mcp.errors.OperationError",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_جلب_جودس_ديتيل": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.get_goods_detail",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_جلب_هوم_جودس": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.get_home_goods",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_سيرتش_جودس": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.search_goods",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_احذف_عنصر": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.delete_item",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_جلب_لوجين_وسير_يد": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.get_login_user_id",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_جلب_مي_جودس_قائمة": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.get_my_goods_list",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_خذ_دون_عنصر": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.take_down_item",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_أضف_فافوريت": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.add_favorite",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_احذف_فافوريت": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.remove_favorite",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_جلب_فافوريتيس": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.get_favorites",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_كلينت_أساس_كسيانيو_ابي_كلينت_أساس": "xianyu_mcp.infrastructure.api.xianyu_client_base.XianyuApiClientBase",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_كلينت_أساس_كسيانيو_ابي_كلينت_أساس_أغلق": "xianyu_mcp.infrastructure.api.xianyu_client_base.XianyuApiClientBase.close",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_كلينت_أغلق_ابي_كلينت": "xianyu_mcp.infrastructure.api.xianyu_client.close_api_client",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_كلينت_جلب_ابي_كلينت": "xianyu_mcp.infrastructure.api.xianyu_client.get_api_client",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_كلينت_كسيانيو_ابي_كلينت": "xianyu_mcp.infrastructure.api.xianyu_client.XianyuApiClient",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_باج_وتيلس_خذ_سكرينشوت": "xianyu_mcp.infrastructure.browser.page_utils.take_screenshot",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_باج_وتيلس_سكرول_إلى_بوتوم": "xianyu_mcp.infrastructure.browser.page_utils.scroll_to_bottom",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_باج_وتيلس_سكرول_باج": "xianyu_mcp.infrastructure.browser.page_utils.scroll_page",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_باج_وتيلس_عشوائي_تأخير": "xianyu_mcp.infrastructure.browser.page_utils.random_delay",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير_أغلق": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager.close",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير_أغلق_تاب": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager.close_tab",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير_امسح_ين_ميموري_سيسيون": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager.clear_in_memory_session",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير_بدء": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager.start",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير_تزامن_كوكيس_ونك": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager.sync_cookies_once",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير_جديد_تاب": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager.new_tab",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير_جلب_لوجين_باج": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager.get_login_page",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_بروسير_ماناجير_هل_رونينج": "xianyu_mcp.infrastructure.browser.browser_manager.BrowserManager.is_running",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_بروسير_ماناجير_جلب_بروسير_ماناجير": "xianyu_mcp.infrastructure.browser.browser_manager.get_browser_manager",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_ستيلث_ابلي_ستيلث_إلى_كونتيكست": "xianyu_mcp.infrastructure.browser.stealth.apply_stealth_to_context",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_ستيلث_جلب_ستيلث_كونتيكست_خيارات": "xianyu_mcp.infrastructure.browser.stealth.get_stealth_context_options",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_ستيلث_جلب_عشوائي_وسير_اجينت": "xianyu_mcp.infrastructure.browser.stealth.get_random_user_agent",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_لوجين_فلو_لوجين_ستاتوس": "xianyu_mcp.infrastructure.browser.login_flow.LoginStatus",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_لوجين_فلو_لوجين_فلو": "xianyu_mcp.infrastructure.browser.login_flow.LoginFlow",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_لوجين_فلو_لوجين_فلو_تشيك_لوجين_ستاتوس": "xianyu_mcp.infrastructure.browser.login_flow.LoginFlow.check_login_status",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_لوجين_فلو_لوجين_فلو_تشيك_لوجين_سكان_ستاتوس": "xianyu_mcp.infrastructure.browser.login_flow.LoginFlow.check_login_scan_status",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_لوجين_فلو_لوجين_فلو_جلب_لوجين_قركود": "xianyu_mcp.infrastructure.browser.login_flow.LoginFlow.get_login_qrcode",
    "كسيانيو_مكب_ينفراستروكتور_ستوراج_كوكي_ستور_جلب_كوكي_ستور": "xianyu_mcp.infrastructure.storage.cookie_store.get_cookie_store",
    "كسيانيو_مكب_ينفراستروكتور_ستوراج_كوكي_ستور_كوكي_ستور": "xianyu_mcp.infrastructure.storage.cookie_store.CookieStore",
    "كسيانيو_مكب_ينفراستروكتور_ستوراج_كوكي_ستور_كوكي_ستور_امسح": "xianyu_mcp.infrastructure.storage.cookie_store.CookieStore.clear",
    "كسيانيو_مكب_ينفراستروكتور_ستوراج_كوكي_ستور_كوكي_ستور_حمّل": "xianyu_mcp.infrastructure.storage.cookie_store.CookieStore.load",
    "كسيانيو_مكب_ينفراستروكتور_ستوراج_كوكي_ستور_كوكي_ستور_حمّل_فاليد": "xianyu_mcp.infrastructure.storage.cookie_store.CookieStore.load_valid",
    "كسيانيو_مكب_ينفراستروكتور_ستوراج_كوكي_ستور_كوكي_ستور_ساف": "xianyu_mcp.infrastructure.storage.cookie_store.CookieStore.save",
    "كسيانيو_مكب_ينفراستروكتور_ستوراج_كوكي_ستور_كوكي_ستور_يكسيستس": "xianyu_mcp.infrastructure.storage.cookie_store.CookieStore.exists",
}

XIANYU_MCP_CONSTS = {
    "كسيانيو_مكب_كونستانتس_كسيانيو_BASE_URL": "xianyu_mcp.constants.XIANYU_BASE_URL",
    "كسيانيو_مكب_مكب_تولس_اكاونت_تولس_LOGIN_مهلة_ثوانٍ": "xianyu_mcp.mcp.tools.account_tools.LOGIN_TIMEOUT_SECONDS",
    "كسيانيو_مكب_مكب_تولس_سال_تولس_بوبليش_PAGE_سيتل_MAX_WAIT_ثوانٍ": "xianyu_mcp.mcp.tools.sale_tools.PUBLISH_PAGE_SETTLE_MAX_WAIT_SECONDS",
    "كسيانيو_مكب_مكب_تولس_سال_تولس_بوبليش_PAGE_سيتل_QUIET_ثوانٍ": "xianyu_mcp.mcp.tools.sale_tools.PUBLISH_PAGE_SETTLE_QUIET_SECONDS",
    "كسيانيو_مكب_مكب_تولس_سال_تولس_بوبليش_URL": "xianyu_mcp.mcp.tools.sale_tools.PUBLISH_URL",
    "كسيانيو_مكب_مكب_تولس_ي_تولس_اناليسيس_برومبت": "xianyu_mcp.mcp.tools.ai_tools.ANALYSIS_PROMPT",
    "كسيانيو_مكب_يرورس_خطأ_كود_LOGIN_ريكويريد": "xianyu_mcp.errors.ErrorCode.LOGIN_REQUIRED",
    "كسيانيو_مكب_يرورس_خطأ_كود_LOGIN_فيليد": "xianyu_mcp.errors.ErrorCode.LOGIN_FAILED",
    "كسيانيو_مكب_يرورس_خطأ_كود_LOGIN_مهلة": "xianyu_mcp.errors.ErrorCode.LOGIN_TIMEOUT",
    "كسيانيو_مكب_يرورس_خطأ_كود_NOT_لوجيد_IN": "xianyu_mcp.errors.ErrorCode.NOT_LOGGED_IN",
    "كسيانيو_مكب_يرورس_خطأ_كود_PAGE_LOAD_فيليد": "xianyu_mcp.errors.ErrorCode.PAGE_LOAD_FAILED",
    "كسيانيو_مكب_يرورس_خطأ_كود_PAGE_مهلة": "xianyu_mcp.errors.ErrorCode.PAGE_TIMEOUT",
    "كسيانيو_مكب_يرورس_خطأ_كود_بروسير_NOT_ينيتياليزيد": "xianyu_mcp.errors.ErrorCode.BROWSER_NOT_INITIALIZED",
    "كسيانيو_مكب_يرورس_خطأ_كود_بروسير_START_فيليد": "xianyu_mcp.errors.ErrorCode.BROWSER_START_FAILED",
    "كسيانيو_مكب_يرورس_خطأ_كود_بروسير_كراشيد": "xianyu_mcp.errors.ErrorCode.BROWSER_CRASHED",
    "كسيانيو_مكب_يرورس_خطأ_كود_ريكويست_فيليد": "xianyu_mcp.errors.ErrorCode.REQUEST_FAILED",
    "كسيانيو_مكب_يرورس_خطأ_كود_سكرينشوت_فيليد": "xianyu_mcp.errors.ErrorCode.SCREENSHOT_FAILED",
    "كسيانيو_مكب_يرورس_خطأ_كود_قركود_NOT_FOUND": "xianyu_mcp.errors.ErrorCode.QRCODE_NOT_FOUND",
    "كسيانيو_مكب_يرورس_خطأ_كود_لوجاوت_فيليد": "xianyu_mcp.errors.ErrorCode.LOGOUT_FAILED",
    "كسيانيو_مكب_يرورس_خطأ_كود_نافيجاتيون_فيليد": "xianyu_mcp.errors.ErrorCode.NAVIGATION_FAILED",
    "كسيانيو_مكب_يرورس_خطأ_كود_نيتورك_ERROR": "xianyu_mcp.errors.ErrorCode.NETWORK_ERROR",
    "كسيانيو_مكب_يرورس_خطأ_كود_ونكنون_ERROR": "xianyu_mcp.errors.ErrorCode.UNKNOWN_ERROR",
    "كسيانيو_مكب_يرورس_خطأ_كود_يليمينت_NOT_FOUND": "xianyu_mcp.errors.ErrorCode.ELEMENT_NOT_FOUND",
    "كسيانيو_مكب_يرورس_خطأ_كود_ينتيرنال_ERROR": "xianyu_mcp.errors.ErrorCode.INTERNAL_ERROR",
    "كسيانيو_مكب_يرورس_خطأ_كود_ينفاليد_باراميتير": "xianyu_mcp.errors.ErrorCode.INVALID_PARAMETER",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_FEED_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.FEED_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_FEED_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.FEED_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_ديتيل_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.DETAIL_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_ديتيل_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.DETAIL_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_سيرتش_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.SEARCH_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_جودس_كلينت_كسيانيو_جودس_ابي_ميكسين_سيرتش_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_goods_client.XianyuGoodsApiMixin.SEARCH_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_LOGIN_USER_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.LOGIN_USER_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_LOGIN_USER_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.LOGIN_USER_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_MY_GOODS_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.MY_GOODS_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_MY_GOODS_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.MY_GOODS_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_احذف_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.DELETE_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_احذف_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.DELETE_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_دونشيلف_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.DOWNSHELF_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_سال_كلينت_كسيانيو_سال_ابي_ميكسين_دونشيلف_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_sale_client.XianyuSaleApiMixin.DOWNSHELF_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_فافوريت_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.FAVORITE_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_فافوريت_LIST_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.FAVORITE_LIST_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_فافوريت_LIST_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.FAVORITE_LIST_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_فافوريت_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.FAVORITE_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_ونفافوريت_API_NAME": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.UNFAVORITE_API_NAME",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_فافوريت_كلينت_كسيانيو_فافوريت_ابي_ميكسين_ونفافوريت_يندبوينت": "xianyu_mcp.infrastructure.api.xianyu_favorite_client.XianyuFavoriteApiMixin.UNFAVORITE_ENDPOINT",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_كلينت_أساس_كسيانيو_ابي_كلينت_أساس_APP_KEY": "xianyu_mcp.infrastructure.api.xianyu_client_base.XianyuApiClientBase.APP_KEY",
    "كسيانيو_مكب_ينفراستروكتور_ابي_كسيانيو_كلينت_أساس_كسيانيو_ابي_كلينت_أساس_BASE_URL": "xianyu_mcp.infrastructure.api.xianyu_client_base.XianyuApiClientBase.BASE_URL",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_ستيلث_USER_AGENT": "xianyu_mcp.infrastructure.browser.stealth.USER_AGENT",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_ستيلث_ستيلث_سكريبتس": "xianyu_mcp.infrastructure.browser.stealth.STEALTH_SCRIPTS",
    "كسيانيو_مكب_ينفراستروكتور_بروسير_لوجين_فلو_كسيانيو_BASE_URL": "xianyu_mcp.infrastructure.browser.login_flow.XIANYU_BASE_URL",
    "كسيانيو_مكب_ينفراستروكتور_ستوراج_كوكي_ستور_كوكي_فيلينام": "xianyu_mcp.infrastructure.storage.cookie_store.COOKIE_FILENAME",
}

IMPORT_MODULES = ['xianyu_mcp', 'xianyu_mcp.config', 'xianyu_mcp.constants', 'xianyu_mcp.errors', 'xianyu_mcp.infrastructure.api.xianyu_client', 'xianyu_mcp.infrastructure.api.xianyu_client_base', 'xianyu_mcp.infrastructure.api.xianyu_favorite_client', 'xianyu_mcp.infrastructure.api.xianyu_goods_client', 'xianyu_mcp.infrastructure.api.xianyu_sale_client', 'xianyu_mcp.infrastructure.browser.browser_manager', 'xianyu_mcp.infrastructure.browser.login_flow', 'xianyu_mcp.infrastructure.browser.page_utils', 'xianyu_mcp.infrastructure.browser.stealth', 'xianyu_mcp.infrastructure.storage.cookie_store', 'xianyu_mcp.logging', 'xianyu_mcp.mcp.tools.account_tools', 'xianyu_mcp.mcp.tools.ai_tools', 'xianyu_mcp.mcp.tools.debug_tools', 'xianyu_mcp.mcp.tools.goods_tools', 'xianyu_mcp.mcp.tools.sale_tools', 'xianyu_mcp.mcp.tools.seller_tools']
IMPORT_CHECK = r"(?<![\w.])(?:xianyu_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XIANYU_MCP_HELP = [
    "# xianyu_mcp - مكتبة xianyu_mcp للغة APL",
]

_XIANYU_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xianyu_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XIANYU_MCP_CONSTS:
        return XIANYU_MCP_CONSTS[word]
    if word in XIANYU_MCP_FUNCS:
        return XIANYU_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XIANYU_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XIANYU_MCP_TOKEN.sub(_xianyu_mcp_replace, text)
