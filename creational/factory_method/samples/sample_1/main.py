# run: python -m creational.factory_method.samples.sample_1.main

# for remove __pycache__ folders in windows:
# Get-ChildItem -Path . -Recurse -Directory -Filter '__pycache__' |
# Remove-Item -Recurse -Force

from creational.factory_method.samples.sample_1.factories import \
    get_sender_factory

if __name__ == "__main__":
    factory = get_sender_factory("parsgreen")
    sender = factory.create_sms_sender()
    sender.send_single_message(
        receiver="09923454312",
        message="Hello"
    )
