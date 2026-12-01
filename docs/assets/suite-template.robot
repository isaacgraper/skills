*** Settings ***
Documentation     One line: what this suite proves, the signal it trusts, known limits.
...               Ticket: STORY-000
...               Each test case maps to one scenario id from 02_scenarios.md.

Library           <library.one>
Library           <library.two>

Test Setup        Run Keywords    <baseline setup>    AND    <assert baseline>
Test Teardown     Run Keywords    Run Keyword And Ignore Error    <release overrides>
...               AND    Run Keyword And Ignore Error    <clear injected state>
...               AND    Run Keyword And Ignore Error    <disable test-only channels>
...               AND    Run Keyword And Ignore Error    <reset device with bounded wait>
...               AND    <harness teardown>

*** Variables ***
${PROJECT}        <project name>
${FEATURE}        <feature name>

*** Test Cases ***

Behavior In A Sentence
    [Documentation]    SC-01. What is stimulated, what proves it, and any limitation.
    [Tags]    ${FEATURE}

    Given <verified baseline>
    When <one stimulus with literal arguments>
    Then Wait Until Keyword Succeeds    10s    1s    <specific assertion>

Boundary Behavior At The Lower Edge
    [Documentation]    SC-02. Below / at / above the limit, one case each.
    [Tags]    ${FEATURE}

    Given <verified baseline>
    When <set the input one step below the limit>
    Then Wait Until Keyword Succeeds    10s    1s    <expected outcome>

Manual Operator Step
    [Documentation]    SC-03. Requires a human action; the harness prompts and waits.
    [Tags]    ${FEATURE}    manual

    Given <verified baseline>
    When Log    "Perform the physical action now"
    And Sleep    30s
    Then Wait Until Keyword Succeeds    180s    5s    <post-action assertion>

*** Keywords ***

<Local Keyword Only If Genuinely Reused>
    [Arguments]    ${arg}
    <literal steps>
