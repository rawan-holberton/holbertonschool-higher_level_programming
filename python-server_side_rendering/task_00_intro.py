#!/usr/bin/python3
"""
Module for generating invitation files from a template.
"""


def generate_invitations(template, attendees):
    """
    Generate personalized invitation files from a template.

    Args:
        template (str): The template string containing placeholders.
        attendees (list): A list of dictionaries containing attendee data.

    Returns:
        None
    """

    # Check template type
    if not isinstance(template, str):
        print("Invalid template type. Expected a string.")
        return

    # Check attendees type
    if (not isinstance(attendees, list) or
            not all(isinstance(item, dict) for item in attendees)):
        print("Invalid attendees type. Expected a list of dictionaries.")
        return

    # Check empty template
    if template == "":
        print("Template is empty, no output files generated.")
        return

    # Check empty attendees
    if len(attendees) == 0:
        print("No data provided, no output files generated.")
        return

    placeholders = [
        "name",
        "event_title",
        "event_date",
        "event_location"
    ]

    # Generate files
    for index, attendee in enumerate(attendees, start=1):
        content = template

        for placeholder in placeholders:
            value = attendee.get(placeholder)

            if value is None:
                value = "N/A"

            content = content.replace(
                "{" + placeholder + "}",
                str(value)
            )

        filename = "output_{}.txt".format(index)

        try:
            with open(filename, "w") as file:
                file.write(content)

        except Exception as error:
            print("Error writing file {}: {}".format(filename, error))
