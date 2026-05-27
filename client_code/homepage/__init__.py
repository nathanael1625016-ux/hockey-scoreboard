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
  
    self.home_name = "Home Team"
    self.away_name = "Away Team"
    self.home_score = 0
    self.away_score = 0
    self.lbl_home_name.text = self.home_team_name
    self.lbl_away_name.text = self.away_team_name
    self.lbl_home_score.text = str(self.home_score)
    self.lbl_away_score.text = str(self.away_score)
  
  @handle("btn_go_edit", "click")
  def btn_go_edit_click(self, **event_args):
    open_form('editpage')

  @handle("btn_save_data", "click")
  def btn_save_data_click(self, **event_args):
    app_tables.scoreboard_settings.add_row(home_name=Module1.home_team_name, home_score=Module1.home_score, away_name=Module1.away_team_name, away_score=Module1.away_score) or anvil.Notification("Saved").show()
