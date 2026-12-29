Feature: BrowserStack demo store

  Scenario: Add a product to the cart
    Given I am on the BrowserStack demo store
    When I add the first product to the cart
    Then the cart shows the product I added
