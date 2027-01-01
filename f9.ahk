#Requires AutoHotkey v2.0

F8::{
    SetTimer(PressF9, 50)
}

Esc::ExitApp

PressF9() {
    Send("{F9}")
}