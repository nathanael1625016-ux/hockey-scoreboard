from ._anvil_designer import homepageTemplate
from anvil import *
import anvil.server
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users
import anvil.server

class homepage(homepageTemplate):
  def __init__(self, **properties):

    self.home_name = properties.get('home_team_name', "Home Team")
    self.away_name = properties.get('away_team_name', "Away Team")
    self.home_score = properties.get('home_score', 0)
    self.away_score = properties.get('away_score', 0)
    self.period = properties.get('period', 1)
    self.timer_seconds = properties.get('timer_seconds', 1200)

    super().__init__(**properties)

    self.lbl_home_name.text = self.home_name
    self.lbl_away_name.text = self.away_name     
    self.lbl_home_score.text = str(self.home_score)
    self.lbl_away_score.text = str(self.away_score)
    self.lbl_period.text = "Period: " + str(self.period)
    self.lbl_timer.text = f"{self.timer_seconds // 60:02d}:{self.timer_seconds % 60:02d}"

  @handle("btn_go_edit", "click")
  def btn_go_edit_click(self, **event_args):
    open_form('editpage', home_team_name=self.home_name, away_team_name=self.away_name, home_score=self.home_score, away_score=self.away_score, period=self.period, timer_seconds=self.timer_seconds)

  @handle("btn_start", "click")
  def btn_start_click(self, **event_args):
    setattr(self, 'timer_seconds', self.timer_seconds - 1) or setattr(self.lbl_timer, 'text', f"{self.timer_seconds // 60:02d}:{self.timer_seconds % 60:02d}") if self.timer_seconds > 0 else setattr(self.timer_1, 'interval', 0)

  @handle("btn_stats", "click")
  def btn_stats_click(self, **event_args):
    anvil.Notification(f"Current Match State: {self.home_name} {self.home_score} - {self.away_score} {self.away_name} (Period {self.period})").show()


 