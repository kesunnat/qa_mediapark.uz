from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.search_input = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.laptop\:flex.items-center.laptop\:sticky.bg-light.w-full.h-\[72px\].top-0.left-0.z-\[40\] > div > div.flex-1.flex.items-center.gap-\[16px\].z-30 > div > form > input')
        self.search_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.laptop\:flex.items-center.laptop\:sticky.bg-light.w-full.h-\[72px\].top-0.left-0.z-\[40\] > div > div.flex-1.flex.items-center.gap-\[16px\].z-30 > div > form > button')
        self.catalog_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.laptop\:flex.items-center.laptop\:sticky.bg-light.w-full.h-\[72px\].top-0.left-0.z-\[40\] > div > div.flex-1.flex.items-center.gap-\[16px\].z-30 > button')
        self.sport_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.laptop\:flex.items-center.laptop\:sticky.bg-light.w-full.h-\[72px\].top-0.left-0.z-\[40\] > div > div.flex-1.flex.items-center.gap-\[16px\].z-30 > div.absolute.left-0.bg-light.top-\[72px\].w-full.z-\[30\].laptopcatalogmenu.max-h-\[calc\(100vh.\-.\37 2px\)\].min-h-\[calc\(100vh.\-.\37 2px\)\] > div > div.min-w-\[315px\].border-light-gray.pr-\[16px\].border-r-\[1px\].overflow-y-auto.menucolumn_nobanner > a.px-\[16px\].py-\[14px\].flex.gap-\[12px\].rounded-\[14px\].text-\[16px\].font-\[500\].items-center.hover\:text-red-primary.hover\:bg-red-secondary.cursor-pointer.hover\:stroke-red-primary.group.stroke-red-primary.text-red-primary.bg-red-secondary')
        self.suitcase_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.z-1.relative.flex.flex-col.grow > div > div > div.mt-\[24px\].pb-24.container.mx-auto > div.grid.grid-cols-4.mt-\[16px\].gap-\[16px\] > div.col-span-1.flex.flex-col.gap-\[24px\] > div:nth-child(1) > div > a:nth-child(2) > div')
        self.basket_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.z-1.relative.flex.flex-col.grow > div > div > div.pb-24.mt-0 > div.grid.grid-cols-5.mx-auto.container.mt-\[24px\] > div.laptop\:col-span-4.col-span-5.laptop\:px-\[10px\] > div.grid.gap-\[6px\].middleM\:gap-\[16px\].pt-3.pb-\[10px\].grid-cols-2.middleM\:grid-cols-3.tablet\:grid-cols-4.laptop\:grid-cols-3.laptopL\:grid-cols-4 > a:nth-child(2) > div.flex.flex-col.gap-1.laptop\:gap-3.grow > div > div > div.flex.items-center.mobileS\:gap-\[5px\].gap-\[10px\] > button')
        self.favorites_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.z-1.relative.flex.flex-col.grow > div > div > div.pb-24.mt-0 > div.grid.grid-cols-5.mx-auto.container.mt-\[24px\] > div.laptop\:col-span-4.col-span-5.laptop\:px-\[10px\] > div.grid.gap-\[6px\].middleM\:gap-\[16px\].pt-3.pb-\[10px\].grid-cols-2.middleM\:grid-cols-3.tablet\:grid-cols-4.laptop\:grid-cols-3.laptopL\:grid-cols-4 > a:nth-child(2) > div.items-center.mobileS\:gap-\[5px\].gap-\[10px\].laptop\:hidden.flex.actions.justify-end.z-\[11\].absolute.laptop\:top-4.laptop\:right-4.right-2\.5.top-2\.5 > button:nth-child(2) > svg')
        self.basket = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.laptop\:flex.items-center.laptop\:sticky.bg-light.w-full.h-\[72px\].top-0.left-0.z-\[40\] > div > div.flex.items-center.justify-end.gap-\[12px\].laptopM\:gap-\[24px\] > a:nth-child(3)')
        self.delete_favorites_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.z-1.relative.flex.flex-col.grow > div > div > div.mx-auto.py-\[25px\].px-\[10px\].max-w-full.w-full.laptop\:container > div > div.laptop\:col-span-2 > div > ul > a > li > div > div.flex.items-center.gap-\[20px\].max-w-\[542px\].w-full > div.flex.flex-col.gap-\[15px\] > div.flex.items-center.gap-\[16px\] > button:nth-child(2)')
        self.delete_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.z-1.relative.flex.flex-col.grow > div > div > div.mx-auto.py-\[25px\].px-\[10px\].max-w-full.w-full.laptop\:container > div > div.laptop\:col-span-2 > div > ul > a > li > div > div.flex.items-center.gap-\[20px\].max-w-\[542px\].w-full > div.flex.flex-col.gap-\[15px\] > div.flex.items-center.gap-\[16px\] > button:nth-child(1)')
        self.stock_btn = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.min-h-\[31px\] > div > div > div > div > div:nth-child(1) > a.hover\:text-blue-primary.whitespace-nowrap.aksiya.mr-4.text-\[12px\].font-\[500\].min-w-\[95px\].bg-no-repeat.min-h-\[25px\].flex.items-center.justify-center.text-light.hover\:\!text-light.hover\:opacity-\[0\.8\]')
        self.discounts = (By.CSS_SELECTOR, r'body > div.min-h-\[100dvh\].flex.flex-col > div.z-1.relative.flex.flex-col.grow > div > div.mt-\[24px\].pb-24.mb-\[24px\] > div > ul > li:nth-child(1) > a > div')

    def enter_search_input(self, search_input):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.search_input)).send_keys(search_input)

    def click_search_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.search_btn)).click()

    def click_catalog_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.catalog_btn)).click()

    def click_sport_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.sport_btn)).click()

    def click_suitcase_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.suitcase_btn)).click()

    def click_basket_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.basket_btn)).click()

    def click_favorites_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.favorites_btn)).click()

    def click_basket(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.basket)).click()

    def click_delete_favorites_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.delete_favorites_btn)).click()

    def click_delete_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.delete_btn)).click()

    def click_stock_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.stock_btn)).click()

    def click_discounts(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.discounts)).click()











