extends Node2D
@onready var lose_sound = $losepanel
@onready var score_sound = $score
@onready var win_sound = $winpanal

@onready var click_sound = $music
@onready var player: CharacterBody2D = $Player
@onready var countdown_label: Label  = $StartCountdown/CountdownLabel
@onready var score_label: Label      = $CanvasLayer/ScoreLabel
@onready var timer_label: Label      = $CanvasLayer/TimerLabel
@onready var gem: Area2D             = $Gem
@onready var game_timer: Timer       = $GameTimer
@onready var win_panel: Panel = $EndGameUI/WinPanel
@onready var lose_panel: Panel = $endGameover/LosePanel

# @onready var enemies = get_tree().get_nodes_in_group("enemies")  # لاحقًا

var time_left: int     = 0
var score: int         = 0
var gem_collected: bool = false

const GEM_THRESHOLD: int = 7
const TOTAL_SCORE: int   = 7
const START_TIME: int    = 90

func _ready() -> void:
	click_sound.play()
	lose_panel.visible = false
	# تعطيل تحرّك اللاعب أثناء العد التنازلي
	player.process_mode = Node.PROCESS_MODE_DISABLED

	player.set_player_name(Global.player_name)
	player.set_character(Global.selected_character)

	gem.visible = false

	# ربط إشارات النجوم
	for star in get_tree().get_nodes_in_group("score"):
		if star.has_signal("collected") and not star.is_connected("collected", Callable(self, "_on_score_collected")):
			star.connect("collected", Callable(self, "_on_score_collected"))

	# ربط إشارة الجوهرة
	if gem.has_signal("collected") and not gem.is_connected("collected", Callable(self, "_on_gem_collected")):
		gem.connect("collected", Callable(self, "_on_gem_collected"))

	# ربط مؤقت اللعبة
	if not game_timer.is_connected("timeout", Callable(self, "_on_game_timer_timeout")):
		game_timer.connect("timeout", Callable(self, "_on_game_timer_timeout"))

	# بدء العد التنازلي
	start_countdown()
func show_lose_panel() -> void:
	lose_panel.visible = true
	player.process_mode = Node.PROCESS_MODE_DISABLED
	game_timer.stop()
	click_sound.stop()
	lose_sound.play()
	
	# وقف الوحوش إذا عندك مثل:
	# for enemy in get_tree().get_nodes_in_group("enemies"):
	#     enemy.process_mode = Node.PROCESS_MODE_DISABLED

func start_countdown() -> void:
	countdown_label.text = ""
	await show_count("3")
	await show_count("2")
	await show_count("1")
	await show_count("Go!")
	countdown_label.visible = false

	player.process_mode = Node.PROCESS_MODE_INHERIT
	time_left = START_TIME
	update_timer_label()
	game_timer.start(1.0)

func show_count(number: String) -> void:
	countdown_label.text = number
	countdown_label.visible = true
	await get_tree().create_timer(1.0).timeout

func update_timer_label() -> void:
	var minutes = time_left / 60
	var seconds = time_left % 60
	var m_str = "0" + str(minutes) if minutes < 10 else str(minutes)
	var s_str = "0" + str(seconds) if seconds < 10 else str(seconds)
	timer_label.text = m_str + ":" + s_str


func _on_score_collected() -> void:
	score += 1
	score_label.text = str(score)
	score_sound.play()
	if score == GEM_THRESHOLD:
		gem.visible = true
		var anim = gem.get_node_or_null("sprite")
		if anim:
			anim.play("Gem")
	_check_end_conditions()

func _on_gem_collected() -> void:
	gem_collected = true
	_check_end_conditions()

func _on_game_timer_timeout() -> void:
	time_left -= 1
	update_timer_label()
	if time_left <= 0:
		game_timer.stop()

	time_left -= 1
	update_timer_label()
	if time_left <= 0:
		game_timer.stop()
		click_sound.stop()
		
		show_lose_panel()
	# لا إجراء عند انتهاء الوقت

func _check_end_conditions() -> void:
	if score >= TOTAL_SCORE and gem_collected:
		game_timer.stop()
		player.process_mode = Node.PROCESS_MODE_DISABLED
		click_sound.stop()
		win_sound.play()
		win_panel.visible = true


func on_player_died() -> void:
	await get_tree().create_timer(1.0).timeout
	get_tree().reload_current_scene()


# إذا أردت أزرار إعادة أو خروج


func _on_button_pressed() -> void:
	get_tree().reload_current_scene()


func _on_button_2_pressed() -> void:
	get_tree().change_scene_to_file("res://Level the game.tscn")
	
	

func _on_buttonff_pressed() -> void:
	get_tree().change_scene_to_file("res://level the game.tscn")


func _on_button_2_rr_pressed() -> void:
	get_tree().reload_current_scene()
