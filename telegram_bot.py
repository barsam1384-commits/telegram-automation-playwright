from playwright.sync_api import sync_playwright
import os
import time

from excel_reader import (
    read_messages,
    read_contacts
)



def send_messages(
        contacts_file,
        message_file
):

    messages = read_messages(message_file)
    contacts = read_contacts(contacts_file)


    with sync_playwright() as p:


        context = p.chromium.launch_persistent_context(
            user_data_dir="telegram_session",
            headless=False
        )


        page = context.new_page()


        page.goto(
            "https://web.telegram.org/a/"
        )
        page.get_by_role(
            "button",
            name="Open menu"
        ).wait_for(timeout=300000)


        page.wait_for_timeout(5000)



        # رفتن مخاطبین

        page.get_by_role(
            "button",
            name="Open menu"
        ).click()


        page.get_by_role(
            "menuitem",
            name="Contacts"
        ).click()



        for name, phone in contacts:


            print(
                f"Creating {name}"
            )


            page.get_by_role(
                "button",
                name="Create New Contact"
            ).click()


            page.wait_for_timeout(1000)



            page.get_by_role(
                "textbox",
                name="Phone Number"
            ).first.fill(phone)



            page.get_by_role(
                "textbox",
                name="First name (required)"
            ).first.fill(name)



            page.get_by_role(
                "button",
                name="Done"
            ).click()



            page.wait_for_timeout(3000)



            message_box = page.get_by_role(
                "textbox",
                name="Message"
            ).first



            for message in messages:


                if os.path.isfile(message):

                    print(
                        "Sending file",
                        message
                    )


                    page.get_by_role(
                        "button",
                        name="Add an attachment"
                    ).click()


                    page.wait_for_timeout(1000)


                    with page.expect_file_chooser() as fc:


                        page.get_by_role(
                            "menuitem",
                            name="Photo or Video"
                        ).click()



                    fc.value.set_files(message)


                    page.wait_for_timeout(1000)


                    page.get_by_role(
                        "button"
                    ).nth(4).click()



                else:


                    message_box.fill(
                        message
                    )


                    page.get_by_role(
                        "button",
                        name="Send Message"
                    ).first.click()



                page.wait_for_timeout(1000)



            print(
                name,
                "done"
            )



        context.close()