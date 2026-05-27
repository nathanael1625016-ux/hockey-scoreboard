from ._anvil_designer import editpageTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
home_team_name = "Home Team"
away_team_name = "Away Team"
home_score = 0
away_score = 0
is_logged_in = False
panel_controls.enabled = is_logged_in
panel_controls.visible = is_logged_in
lbl_new_score_home.text = str(home_score)
lbl_new_score_away.text = str(away_score)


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
    setattr(Module1, 'home_score', Module1.home_score+1) or setattr(self.lbl_new_score_home, 'text', str(Module1.home_score))

  @handle("btn_min_home", "click")
  def btn_min_home_click(self, **event_args):
    setattr(Module1, 'home_score', Module1.home_score-1 if Module1.home_score > 1 else 0) or setattr(self.lbl_new_score_home, 'text', str(Module1.home_score))
  @handle("btn_add_away", "click")
  def btn_add_away_click(self, **event_args):
    setattr(Module1, 'away_score', Module1.away_score+1) or setattr(self.lbl_new_score_away, 'text', str(Module1.away_score))

  @handle("btn_min_home", "click")
  def btn_min_away_click(self, **event_args):
    setattr(Module1, 'away_score', Module1.away_score-1 if Module1.away_score > 1 else 0) or setattr(self.lbl_new_score_away, 'text', str(Module1.away_score))

  @handle("btn_reset", "click")
  def btn_reset_click(self, **event_args):
    setattr(Module1, 'home_team_name', "Home Team") or setattr(Module1, 'away_team_name', "Away Team") or setattr(Module1, 'home_score', 0) or setattr(Module1, 'away_score', 0) or setattr(Module1, 'period', 1) or setattr(self.lbl_edit_home_score, 'text', "0") or setattr(self.lbl_edit_away_score, 'text', "0") or anvil.Notification("Done").show()

  @handle("btn_back", "click")
  def btn_back_click(self, **event_args):
    open_form('homepage')
