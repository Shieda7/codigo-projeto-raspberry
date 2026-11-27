import time
import board
import digitalio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

# Inicializa o teclado USB HID
kbd = Keyboard(usb_hid.devices)

# Pinos GPIO na ordem exata das teclas 1 a 9 (layout Numpad)
BUTTON_PINS = [
    board.GP5,   # Tecla 1 -> F13
    board.GP8,   # Tecla 2 -> F14
    board.GP22,  # Tecla 3 -> F15
    board.GP6,   # Tecla 4 -> F16
    board.GP9,   # Tecla 5 -> F17
    board.GP21,  # Tecla 6 -> F18
    board.GP7,   # Tecla 7 -> F19
    board.GP10,  # Tecla 8 -> F20
    board.GP15   # Tecla 9 -> F21
]

# Teclas virtuais enviadas ao PC (F13 a F21)
KEY_MAP = [
    Keycode.F13,  # Tecla 1
    Keycode.F14,  # Tecla 2
    Keycode.F15,  # Tecla 3
    Keycode.F16,  # Tecla 4
    Keycode.F17,  # Tecla 5
    Keycode.F18,  # Tecla 6
    Keycode.F19,  # Tecla 7
    Keycode.F20,  # Tecla 8
    Keycode.F21   # Tecla 9
]

# Configura cada pino como entrada com resistor Pull-Up interno
buttons = []
for pin in BUTTON_PINS:
    btn = digitalio.DigitalInOut(pin)
    btn.direction = digitalio.Direction.INPUT
    btn.pull = digitalio.Pull.UP
    buttons.append(btn)

# Guarda o estado anterior de cada botão
last_states = [True] * len(buttons)

print("Stream Deck pronto a ser utilizado!")

while True:
    for i, btn in enumerate(buttons):
        current_state = btn.value  # True = Solto, False = Pressionado (Pull-Up)
        
        # Botão acabou de ser pressionado
        if not current_state and last_states[i]:
            kbd.press(KEY_MAP[i])
            time.sleep(0.02)  # Debounce simples
            
        # Botão acabou de ser solto
        elif current_state and not last_states[i]:
            kbd.release(KEY_MAP[i])
            time.sleep(0.02)
            
        last_states[i] = current_state
        
    time.sleep(0.01)
