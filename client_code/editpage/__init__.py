from ._anvil_designer import editpageTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class editpage(editpageTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    super().__init__(**properties)

    # Any code you write here will run before the form opens.

  @handle("btn_login", "click")
  def btn_login_click(self, **event_args):
    if anvil.users.login_with_form() :
     setattr(Module1, 'is_logged_in', True) 
    else :
      setattr(Module1, 'is_logged_in', False)

  @handle("btn_edit_home_name", "click")
  def btn_edit_home_name_click(self, **event_args):
    setattr(Module1, 'home_team_name', self.txt_edit_home_name.text) or anvil.Notification("Team name changed.").show

  @handle("btn_edit_away_name", "click")
  def btn_edit_away_name_click(self, **event_args):
    setattr(Module1, 'away_team_name', self.txt_edit_away_name.text) or anvil.Notification("Team name changed.").show

  @handle("btn_add_home", "click")
  def btn_add_home_click(self, **event_args):
    setattr(Module1, 'home_score', Module1.home_score+1) or setattr(self.lbl_edit_home_score, 'text', str(Module1.home_score))

  @handle("btn_min_home", "click")
  def btn_min_home_click(self, **event_args):
    setattr(Module1, 'home_score', Module1.home_score) or setattr(self.lbl_edit_home_score, 'text', str(Module1.home_score))
