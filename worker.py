import logging
import os
import sys
import time
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from sms import SendSms

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

PHONE_ENV_VARS = ["PHONE", "TARGET_PHONE"]
DEFAULT_CYCLE_DELAY_SECONDS = 5.0


def get_phone():
    for var in PHONE_ENV_VARS:
        value = os.environ.get(var)
        if value:
            return value.strip()
    raise SystemExit(
        "Environment variable PHONE or TARGET_PHONE must be set to a 10-digit Turkish phone number without country code."
    )


def normalize_phone(phone):
    phone = phone.strip()
    if phone.startswith("+90"):
        phone = phone[3:]
    elif phone.startswith("90") and len(phone) == 12:
        phone = phone[2:]

    if not phone.isdigit() or len(phone) != 10:
        raise ValueError(
            "PHONE/TARGET_PHONE must be 10 digits long and contain only numbers, e.g. 5051234567."
        )

    return phone


def get_cycle_delay():
    value = os.environ.get("CYCLE_DELAY_SECONDS", str(DEFAULT_CYCLE_DELAY_SECONDS))
    try:
        delay = float(value)
        if delay < 0:
            raise ValueError("CYCLE_DELAY_SECONDS cannot be negative.")
        return delay
    except ValueError as exc:
        raise SystemExit(f"Invalid CYCLE_DELAY_SECONDS: {exc}")


def get_services():
    return sorted(
        [attr for attr in dir(SendSms) if callable(getattr(SendSms, attr)) and not attr.startswith("__")]
    )


def run_loop(phone, cycle_delay):
    services = get_services()
    logging.info("Starting Render worker for phone %s", phone)
    logging.info("Service methods loaded: %s", services)
    logging.info("Cycle delay set to %s seconds", cycle_delay)

    while True:
        send_sms = SendSms(phone, mail="")
        for service_name in services:
            try:
                getattr(send_sms, service_name)()
            except Exception:
                logging.exception("Unhandled error in service %s", service_name)
            time.sleep(0.1)

        logging.info("One full send cycle completed for %s", phone)
        time.sleep(cycle_delay)


if __name__ == "__main__":
    phone = normalize_phone(get_phone())
    delay = get_cycle_delay()
    run_loop(phone, delay)
