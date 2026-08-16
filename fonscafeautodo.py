import pyautogui
import time

DANZABUROU_POS = (230, 1100)
OPEN_SHOP_POS = (2295, 1340)
CLAIM_POS = (1563, 1118)

WAIT_SECONDS = 2 * 60 + 15  # 2 min 15 sec

print("Starting in 3 seconds")
time.sleep(3)

try:
    while True:
        pyautogui.click(DANZABUROU_POS)
        time.sleep(0.5)

        pyautogui.click(OPEN_SHOP_POS)
        print(f"Opened shop. Waiting {WAIT_SECONDS} seconds...")

        time.sleep(WAIT_SECONDS)

        pyautogui.click(CLAIM_POS)
        print("Claimed. Restarting loop.\n")
        time.sleep(1)
except KeyboardInterrupt:
    print("\nStopped by user.")