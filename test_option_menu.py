# -*- coding: utf-8 -*-
"""
Created on Sun Dec 29 20:53:29 2024

@author: Avinash
"""

from streamlit_option_menu import option_menu

def main():
    option = option_menu(
        menu_title="Test Menu",
        options=["Home", "About"],
        icons=["house", "info"],
        menu_icon="cast",
        default_index=0,
    )
    print("Streamlit Option Menu Working!")

main()