Feature: BrowserStack Local

  Scenario: Open a page served through BrowserStack Local
    Given I open the BrowserStack Local test page
    Then the page title is "BrowserStack Local"
