from tkinter import PhotoImage
from datetime import datetime, timedelta
import customtkinter
import os
from PIL import Image, ImageTk
import re
import csv

from customtkinter import CTkImage


# Please change ASSET and  IMAGE_LIB to your libarys!
# Or make folders named exactly the same!
# Otherwise the programm WILL chrash!
ASSET = "Assets/"
IMAGE_LIB = "Assets/Images/"

PROGRAMM_NAME = "Example Programm!"

Theme = "dark-blue"
ActivUI = "UI_0"

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")

root = customtkinter.CTk()
root.geometry("900x450")
root.resizable(True, True)

left_frame = customtkinter.CTkFrame(master=root, width=250, corner_radius=0)
left_frame.pack(side="left", fill="y")

main_frame = customtkinter.CTkFrame(master=root, corner_radius=0)
main_frame.pack(side="left", fill="both", expand=True, padx=20, pady=20)


# Setting for the Table Example!

# Ths Value controlls the x size for each collum
UI_1_PADDING_X = 25

# This will change the height of each collum
UI_1_PADDING_Y = 5


def ui_0():
    global ActivUI
    ActivUI = "UI_0"
    for widget in main_frame.winfo_children():
        widget.destroy()

    title_label_m = customtkinter.CTkLabel(master=main_frame, text=PROGRAMM_NAME, font=("Roboto", 24))
    title_label_m.pack(pady=16, padx=10)

    info = customtkinter.CTkLabel(
        master=main_frame,
        text=f"Put a description here!",
        font=("Roboto", 20),
        wraplength=600,
        anchor="w"
    )
    info.pack(pady=10, padx=10)

    img = customtkinter.CTkImage(dark_image=Image.open(f"{IMAGE_LIB}home_pic.jpg"),
                                 light_image=Image.open(f"{IMAGE_LIB}home_pic.jpg"), size=(450, 320))
    background_label = customtkinter.CTkLabel(master=main_frame, image=img, text="")
    background_label.pack(pady=10)

    background_label.image = img


def ui_1():
    global ActivUI
    ActivUI = "UI_1"

    for widget in main_frame.winfo_children():
        widget.destroy()

    title_label_m = customtkinter.CTkLabel(master=main_frame, text="Table Name",
                                           font=("Roboto", 24))
    title_label_m.pack(pady=16, padx=10)

    container = customtkinter.CTkFrame(master=main_frame)
    container.pack(fill="both", expand=True, padx=10, pady=10)

    appearance_mode = customtkinter.get_appearance_mode()
    canvas_bg = "gray16" if appearance_mode == "Dark" else "gray85"

    canvas = customtkinter.CTkCanvas(container, bg=canvas_bg, highlightthickness=0)
    scrollbar = customtkinter.CTkScrollbar(container, orientation="vertical", command=canvas.yview)

    scrollable_frame = customtkinter.CTkFrame(canvas)
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    header_font = ("Roboto", 18, "bold")
    table_lable_0 = customtkinter.CTkLabel(scrollable_frame, text="Lable 0", font=header_font)
    table_lable_0.grid(row=0, column=0, padx=UI_1_PADDING_X, pady=UI_1_PADDING_Y)

    table_lable_1 = customtkinter.CTkLabel(scrollable_frame, text="Lable 1", font=header_font)
    table_lable_1.grid(row=0, column=1, padx=UI_1_PADDING_X, pady=UI_1_PADDING_Y)

    table_lable_2 = customtkinter.CTkLabel(scrollable_frame, text="Lable 2", font=header_font)
    table_lable_2.grid(row=0, column=2, padx=UI_1_PADDING_X, pady=UI_1_PADDING_Y)

    table_lable_3 = customtkinter.CTkLabel(scrollable_frame, text="Lable 3", font=header_font)
    table_lable_3.grid(row=0, column=3, padx=UI_1_PADDING_X, pady=UI_1_PADDING_Y)

    info = [["Placeholder - 0.0", "Placeholder - 1.0", "Placeholder - 2.0", "Placeholder - 3.0"],
            ["Placeholder - 0.1", "Placeholder - 1.1", "Placeholder - 2.1", "Placeholder - 3.1"]]

    row = 1
    for sub_info in info:
        if sub_info[3] != "N/A":
            sub_info_label_0 = customtkinter.CTkLabel(scrollable_frame, text=sub_info[0], font=("Roboto", 16))
            sub_info_label_0.grid(row=row, column=0, padx=UI_1_PADDING_X, pady=UI_1_PADDING_Y, sticky="w")

            sub_info_label_1 = customtkinter.CTkLabel(scrollable_frame, text=sub_info[1], font=("Roboto", 16))
            sub_info_label_1.grid(row=row, column=1, padx=UI_1_PADDING_X, pady=UI_1_PADDING_Y, sticky="w")

            sub_info_label_2 = customtkinter.CTkLabel(scrollable_frame, text=sub_info[2], font=("Roboto", 16))
            sub_info_label_2.grid(row=row, column=2, padx=UI_1_PADDING_X, pady=UI_1_PADDING_Y, sticky="w")

            sub_info_label_3 = customtkinter.CTkLabel(scrollable_frame, text=sub_info[3], font=("Roboto", 16))
            sub_info_label_3.grid(row=row, column=3, padx=UI_1_PADDING_X, pady=UI_1_PADDING_Y, sticky="w")
        row += 1


def ui_2():
    global color_selector, ActivUI
    ActivUI = "UI_2"

    for widget in main_frame.winfo_children():
        widget.destroy()


def create_ui():
    global offer_button, prices_button, check_button, mode_label, mode_selector, color_label, color_selector, title_label, Home_button

    for widget in left_frame.winfo_children():
        if isinstance(widget, customtkinter.CTkButton):
            widget.destroy()
        if isinstance(widget, customtkinter.CTkOptionMenu):
            widget.destroy()
        if isinstance(widget, customtkinter.CTkLabel):
            widget.destroy()

    title_label = customtkinter.CTkLabel(master=left_frame, text=PROGRAMM_NAME, font=("Roboto", 26))
    title_label.pack(pady=16, padx=10)

    Home_button = customtkinter.CTkButton(master=left_frame, text="Home", font=("Roboto", 18), command=ui_0)
    Home_button.pack(pady=10, padx=10)

    offer_button = customtkinter.CTkButton(master=left_frame, text="Exsamble Table", font=("Roboto", 18), command=ui_1)
    offer_button.pack(pady=10, padx=10)

    prices_button = customtkinter.CTkButton(master=left_frame, text="Blank", font=("Roboto", 18), command=ui_2)
    prices_button.pack(pady=10, padx=10)

    check_button = customtkinter.CTkButton(master=left_frame, text="Exable Funktion", font=("Roboto", 18),
                                           command=example_command_0)
    check_button.pack(pady=10, padx=10)

    color_selector = customtkinter.CTkOptionMenu(left_frame, values=["dark-blue", "green", "blue"],
                                                 command=change_color)
    color_selector.pack(pady=2, side="bottom", anchor="w", padx=10)

    if Theme == "green":
        color_selector.set("green")
    elif Theme == "blue":
        color_selector.set("blue")

    color_label = customtkinter.CTkLabel(left_frame, text="Color Theme:", font=("Roboto", 14))
    color_label.pack(pady=(5, 2), side="bottom", anchor="w", padx=10)

    mode_selector = customtkinter.CTkOptionMenu(left_frame, values=["Dark", "Light"], command=change_mode)
    mode_selector.pack(pady=2, side="bottom", anchor="w", padx=10)

    appearance_mode = customtkinter.get_appearance_mode()
    if appearance_mode == "Light":
        mode_selector.set("Light")

    mode_label = customtkinter.CTkLabel(left_frame, text="Mode:", font=("Roboto", 14))
    mode_label.pack(pady=(10, 2), side="bottom", anchor="w", padx=10)


def change_mode(mode):
    customtkinter.set_appearance_mode(mode)
    create_ui()
    if ActivUI == "UI_0":
        ui_0()
    elif ActivUI == "UI_1":
        ui_1()
    elif ActivUI == "UI_2":
        ui_2()


def change_color(theme):
    global Theme, ActivUI
    customtkinter.set_default_color_theme(theme)
    Theme = theme
    create_ui()
    if ActivUI == "UI_0":
        ui_0()
    elif ActivUI == "UI_1":
        ui_1()
    elif ActivUI == "UI_2":
        ui_2()


def example_command_0():
    print("Hello World!")


create_ui()
ui_0()

root.mainloop()
