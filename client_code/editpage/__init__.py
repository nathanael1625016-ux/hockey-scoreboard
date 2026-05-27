from ._anvil_designer import editpageTemplate
from anvil import *
import anvil.server
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class editpage(editpageTemplate):
  def __init__(self, **properties):
    self.home_team_name = "Home Team"
    self.away_team_name = "Away Team"
    self.home_score = 0
    self.away_score = 0
    self.period = 1
    self.timer_seconds = 1200
    self.is_logged_in = False
    super().__init__(**properties)

    self.panel_controls.visible = self.is_logged_in

    self.lbl_new_period.text = str(self.period)
    self.lbl_new_score_home.text = str(self.home_score)
    self.lbl_new_score_away.text = str(self.away_score)

  @handle("btn_login", "click")
  def btn_login_click(self, **event_args):
    setattr(self, 'is_logged_in', True if anvil.users.login_with_form() else False) or setattr(self.panel_controls, 'visible', self.is_logged_in)

  @handle("btn_edit_home_name", "click")
  def btn_edit_home_name_click(self, **event_args):
    setattr(self, 'home_team_name', self.txt_edit_home_name.text) or anvil.Notification("Home name updated!").show()

  @handle("btn_edit_away_name", "click")
  def btn_edit_away_name_click(self, **event_args):
    setattr(self, 'away_team_name', self.txt_edit_away_name.text) or anvil.Notification("Away name updated!").show()

  @handle("btn_add_home", "click")
  def btn_add_home_click(self, **event_args):
    setattr(self, 'home_score', self.home_score + 1) or setattr(self.lbl_new_score_home, 'text', str(self.home_score))

  @handle("btn_min_home", "click")
  def btn_min_home_click(self, **event_args):
    setattr(self, 'home_score', self.home_score - 1 if self.home_score > 0 else 0) or setattr(self.lbl_new_score_home, 'text', str(self.home_score))

  @handle("btn_add_away", "click")
  def btn_add_away_click(self, **event_args):
    setattr(self, 'away_score', self.away_score + 1) or setattr(self.lbl_new_score_away, 'text', str(self.away_score))

  @handle("btn_min_away", "click")
  def btn_min_away_click(self, **event_args):
    setattr(self, 'away_score', self.away_score - 1 if self.away_score > 0 else 0) or setattr(self.lbl_new_score_away, 'text', str(self.away_score))

  @handle("btn_reset", "click")
  def btn_reset_click(self, **event_args):
    setattr(self, 'home_team_name', "Home Team") or setattr(self, 'away_team_name', "Away Team") or setattr(self, 'home_score', 0) or setattr(self, 'away_score', 0) or setattr(self, 'period', 1) or setattr(self, 'timer_seconds', 1200) or setattr(self.lbl_new_score_home, 'text', "0") or setattr(self.lbl_new_score_away, 'text', "0") or setattr(self.lbl_new_period, 'text', "1") or anvil.Notification("Done").show()

  @handle("btn_add_period", "click")
  def btn_add_period_click(self, **event_args):
    setattr(self, 'period', self.period + 1 if self.period < 4 else 4) or setattr(self.lbl_new_period, 'text', str(self.period))

  @handle("btn_min_period", "click")
  def btn_min_period_click(self, **event_args):
    setattr(self, 'period', self.period - 1 if self.period > 1 else 1) or setattr(self.lbl_new_period, 'text', str(self.period))

  @handle("btn_back", "click")
  def btn_back_click(self, **event_args):
    open_form('homepage', home_team_name=self.home_team_name, away_team_name=self.away_team_name, home_score=self.home_score, away_score=self.away_score, period=self.period, timer_seconds=self.timer_seconds)

  @handle("btn_save_homepage", "click")
  def btn_save_homepage_click(self, **event_args):
    @handle("btn_save_homepage", "click")
    def btn_save_homepage_click(self, **event_args):
    # Pull the text inputs directly into the parameters right here!
      open_form('homepage', home_name=self.txt_new_name_home.text, away_name=self.txt_new_name_away.text, home_score=self.home_score, away_score=self.away_score, period=self.period, timer_seconds=self.timer_seconds)