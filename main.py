import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:

    # TRACKERS

    page_logo = (By.CLASS_NAME, 'logo')
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, '.button.round')
    comfort_title = (By.CLASS_NAME, 'tcard-title')
    phone_button = (By.CLASS_NAME, 'np-button')
    phone_field = (By.ID, 'phone')
    submit_button = (By.CSS_SELECTOR, '[type="submit"]')
    phone_code_field = (By.ID, 'code')
    confirm_phone_code_button = (By.CSS_SELECTOR, '.button.full')
    credit_card_button = (By.CSS_SELECTOR, '.pp-button.filled')
    add_card_button = (By.CSS_SELECTOR, '.pp-row.disabled')
    card_number_field = (By.CSS_SELECTOR, '#number.card-input')
    code_card_field = (By.CSS_SELECTOR, '#code.card-input')
    add_card_information_button = (By.CSS_SELECTOR, '.pp-buttons > button[type="submit"]')
    close_add_card_section_button = (By.CSS_SELECTOR, '.payment-picker.open > .modal > .section.active > .close-button.section-close')
    driver_message_field = (By.CSS_SELECTOR, '#comment.input')
    blanket_and_handkerchiefs_switch = (By.CLASS_NAME, 'switch')
    blanket_and_handkerchiefs_checkbox_input = (By.CSS_SELECTOR, '.switch > input[type="checkbox"]')
    ice_cream_counter_value = (By.CLASS_NAME, 'counter-value')
    ice_cream_counter_plus = (By.CLASS_NAME, 'counter-plus')
    request_find_taxi_button = (By.CLASS_NAME, 'smart-button')
    find_driver_modal = (By.CLASS_NAME, 'order-body')
    driver_rating_number = (By.CLASS_NAME, 'order-btn-rating')

    def __init__(self, driver):
        self.driver = driver

    # INTERACTIONS

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, address_from, address_to):
        self.driver.find_element(*self.from_field).send_keys(address_from)
        self.driver.find_element(*self.to_field).send_keys(address_to)

    def wait_for_element(self, locator):
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(locator))

    def click_request_taxi_button(self):
        self.driver.find_element(*self.request_taxi_button).click()

    def click_comfort_button(self):
        self.driver.find_elements(*self.comfort_title)[4].click()

    def get_comfort_title(self):
        return self.driver.find_elements(*self.comfort_title)[4].text

    def click_phone_button(self):
        self.driver.find_element(*self.phone_button).click()

    def click_submit_button(self):
        self.driver.find_element(*self.submit_button).click()

    def click_confirm_phone_code_button(self):
        self.driver.find_elements(*self.confirm_phone_code_button)[1].click()

    def click_add_card_button(self):
        self.driver.find_element(*self.add_card_button).click()

    def click_credit_card_button(self):
        self.driver.find_element(*self.credit_card_button).click()

    def click_add_card_information_button(self):
        self.driver.find_element(*self.add_card_information_button).click()

    def click_close_add_card_section_button(self):
        self.driver.find_element(*self.close_add_card_section_button).click()

    def set_phone(self, phone):
        self.driver.find_element(*self.phone_field).send_keys(phone)

    def get_phone(self):
        return self.driver.find_element(*self.phone_field).get_property('value')

    def set_phone_code(self, code):
        self.driver.find_element(*self.phone_code_field).send_keys(code)

    def get_phone_code(self):
        return self.driver.find_element(*self.phone_code_field).get_property('value')

    def set_card_number(self, card_number):
        self.driver.find_element(*self.card_number_field).send_keys(card_number)

    def set_code_card(self, code_card):
        self.driver.find_element(*self.code_card_field).send_keys(code_card)

    def get_card_number(self):
        return self.driver.find_element(*self.card_number_field).get_property('value')

    def get_code_card(self):
        return self.driver.find_element(*self.code_card_field).get_property('value')

    def tab_card_number_field(self):
        self.driver.find_element(*self.card_number_field).send_keys(Keys.TAB)

    def set_driver_message_field(self, message):
        self.driver.find_element(*self.driver_message_field).send_keys(message)

    def get_driver_message_field(self):
        return self.driver.find_element(*self.driver_message_field).get_property('value')

    def click_blanket_and_handkerchiefs_switch_button(self):
        self.driver.find_elements(*self.blanket_and_handkerchiefs_switch)[0].click()

    def is_blanket_and_handkerchiefs_switch_button_active(self):
        return self.driver.find_elements(*self.blanket_and_handkerchiefs_checkbox_input)[0].is_selected()

    def click_ice_cream_counter_plus(self):
        self.driver.find_element(*self.ice_cream_counter_plus).click()

    def get_ice_cream_counter_value(self):
        return self.driver.find_element(*self.ice_cream_counter_value).text

    def click_request_find_taxi_button(self):
        self.driver.find_element(*self.request_find_taxi_button).click()

    def is_find_driver_modal_visible(self):
        return self.driver.find_element(*self.find_driver_modal).is_displayed()


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        options = webdriver.ChromeOptions()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        cls.driver = webdriver.Chrome(options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.wait_for_element(routes_page.to_field)
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.wait_for_element(routes_page.request_taxi_button)
        routes_page.click_request_taxi_button()
        routes_page.click_comfort_button()
        assert "Comfort" == routes_page.get_comfort_title(), "Opción seleccionada incorrecta"

    def test_fill_phone_number_field(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_phone_button()
        routes_page.set_phone(data.phone_number)
        assert data.phone_number == routes_page.get_phone()
        routes_page.click_submit_button()
        code = retrieve_phone_code(routes_page.driver)
        routes_page.set_phone_code(code)
        assert code == routes_page.get_phone_code()
        routes_page.click_confirm_phone_code_button()

    def test_add_credit_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_credit_card_button()
        routes_page.click_add_card_button()
        card_number = data.card_number
        card_code = data.card_code
        routes_page.set_card_number(card_number)
        routes_page.set_code_card(card_code)
        assert card_code == routes_page.get_code_card()
        assert card_number == routes_page.get_card_number()
        routes_page.tab_card_number_field()
        routes_page.click_add_card_information_button()
        routes_page.click_close_add_card_section_button()

    def test_write_a_message_for_the_driver(self):
        routes_page = UrbanRoutesPage(self.driver)
        message_for_driver = data.message_for_driver
        routes_page.set_driver_message_field(message_for_driver)
        assert message_for_driver == routes_page.get_driver_message_field(), "Mensaje incorrecto"

    def test_add_delivery_requirements(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_blanket_and_handkerchiefs_switch_button()
        assert routes_page.is_blanket_and_handkerchiefs_switch_button_active(), "Switch no seleccionado"

    def test_request_2_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        for i in range(2):
            routes_page.click_ice_cream_counter_plus()
        ice_cream_count_value = routes_page.get_ice_cream_counter_value()
        assert ice_cream_count_value == '2', "Valor incorrecto"

    def test_find_taxi_modal_appears(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_request_find_taxi_button()
        is_find_taxi_modal_visible = routes_page.is_find_driver_modal_visible()
        assert is_find_taxi_modal_visible, 'Ocurrió un error con el modal'

    def test_driver_info_is_visible_after_waiting(self):
        routes_page = UrbanRoutesPage(self.driver)
        driver_rating_element = WebDriverWait(self.driver, 100).until(ec.visibility_of_element_located(routes_page.driver_rating_number))
        assert driver_rating_element.is_displayed(), "No visible"

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
