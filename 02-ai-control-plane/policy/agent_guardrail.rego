package osde.agent_guardrail

default allow := false

allow if {
    input.signed == true
    input.trust_domain != ""
    input.action != ""
}
