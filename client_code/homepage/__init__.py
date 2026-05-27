from ._anvil_designer import homepageTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users

class homepage(homepageTemplate):
  def __init__(self, **properties):
    super().__init__(**properties)

  @handle("btn_go_edit", "click")
  def btn_go_edit_click(self, **event_args):
    open_form('editpage')
