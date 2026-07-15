from openpyxl import load_workbook


def read_messages(message_file):

    wb = load_workbook(message_file)
    ws = wb.active

    messages = []

    for row in ws["A"]:
        if row.value:
            messages.append(str(row.value))

    return messages



def read_contacts(contact_file):

    wb = load_workbook(contact_file)
    ws = wb.active

    contacts = []

    for row in ws.iter_rows(
        min_row=2,
        values_only=True
    ):

        name = str(row[0])
        phone = str(row[1])

        contacts.append(
            (name, phone)
        )

    return contacts