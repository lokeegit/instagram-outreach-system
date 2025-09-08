import sys
import time
import random
import threading
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                            QLabel, QLineEdit, QPushButton, QTextEdit, QSpinBox, 
                            QProgressBar, QGroupBox, QMessageBox, QComboBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, pyqtSlot
from PyQt5.QtGui import QFont, QIcon
from instagrapi import Client
from instagrapi.exceptions import ClientError, LoginRequired, PleaseWaitFewMinutes

class InstagramWorker(QThread):
    update_signal = pyqtSignal(str)
    progress_signal = pyqtSignal(int)
    error_signal = pyqtSignal(str)
    complete_signal = pyqtSignal()
    
    def __init__(self, username, password, hashtag, followers_threshold, message_templates, message_count):
        super().__init__()
        self.username = username
        self.password = password
        self.hashtag = hashtag
        self.followers_threshold = followers_threshold
        self.message_templates = message_templates
        self.message_count = message_count
        self.client = Client()
        self.running = True
        
    def run(self):
        try:
            self.update_signal.emit("Logging in to Instagram...")
            try:
                self.client.login(self.username, self.password)
                self.update_signal.emit("Login successful!")
            except (ClientError, LoginRequired) as e:
                self.error_signal.emit(f"Login failed: {str(e)}")
                return
            
            self.update_signal.emit(f"Searching for users with hashtag #{self.hashtag}...")
            
            try:
                # Get medias by hashtag
                medias = self.client.hashtag_medias_recent(self.hashtag, amount=50)
                if not medias:
                    self.update_signal.emit(f"No posts found with hashtag #{self.hashtag}")
                    return
                
                self.update_signal.emit(f"Found {len(medias)} posts with the hashtag #{self.hashtag}")
                
                processed_users = set()
                successful_messages = 0
                
                total_users = len(medias)
                for i, media in enumerate(medias):
                    if not self.running:
                        self.update_signal.emit("Operation cancelled by user.")
                        return
                    
                    user_id = media.user.pk
                    username = media.user.username
                    
                    # Skip if we've already processed this user
                    if user_id in processed_users:
                        continue
                    
                    processed_users.add(user_id)
                    
                    # Update progress
                    progress = int((i / total_users) * 100)
                    self.progress_signal.emit(progress)
                    
                    self.update_signal.emit(f"Getting info for user: {username}...")
                    
                    try:
                        # Get full user info
                        user_info = self.client.user_info(user_id)
                        follower_count = user_info.follower_count
                        
                        self.update_signal.emit(f"User: {username} - Followers: {follower_count}")
                        
                        # Check if user meets follower threshold
                        if follower_count >= self.followers_threshold:
                            self.update_signal.emit(f"User {username} meets follower threshold. Sending message...")
                            
                            # Select a random message template
                            message = random.choice(self.message_templates).format(name=username)
                            
                            try:
                                # Send the message
                                thread_id = self.client.direct_send(text=message, user_ids=[user_id])
                                self.update_signal.emit(f"✅ Message sent to {username}: \"{message}\"")
                                successful_messages += 1
                                
                                # Stop if we've sent enough messages
                                if successful_messages >= self.message_count:
                                    self.update_signal.emit(f"Reached target of {self.message_count} messages. Stopping.")
                                    break
                                
                                # Wait to avoid rate limiting
                                time.sleep(random.uniform(30, 45))
                                
                            except ClientError as e:
                                self.update_signal.emit(f"⚠️ Failed to send message to {username}: {str(e)}")
                        else:
                            self.update_signal.emit(f"Skipping {username} - Not enough followers ({follower_count})")
                    
                    except ClientError as e:
                        self.update_signal.emit(f"⚠️ Error getting info for {username}: {str(e)}")
                    
                    except PleaseWaitFewMinutes as e:
                        self.update_signal.emit(f"⚠️ Rate limited! Waiting 5 minutes before continuing...")
                        time.sleep(300)  # Wait 5 minutes
                    
                    # Small delay between user checks
                    time.sleep(random.uniform(2, 5))
                
                self.update_signal.emit(f"Completed! Successfully sent {successful_messages} messages.")
                self.progress_signal.emit(100)
                self.complete_signal.emit()
                
            except ClientError as e:
                self.error_signal.emit(f"Instagram API error: {str(e)}")
            except Exception as e:
                self.error_signal.emit(f"Unexpected error: {str(e)}")
                
        except Exception as e:
            self.error_signal.emit(f"Critical error: {str(e)}")
    
    def stop(self):
        self.running = False

class InstagramAutomationApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.worker = None
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("Instagram Automation Tool")
        self.setGeometry(100, 100, 800, 700)
        
        # Main widget and layout
        main_widget = QWidget()
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
        
        # Login group
        login_group = QGroupBox("Instagram Login")
        login_layout = QVBoxLayout()
        
        # Username and password fields
        username_layout = QHBoxLayout()
        username_label = QLabel("Username:")
        self.username_input = QLineEdit()
        username_layout.addWidget(username_label)
        username_layout.addWidget(self.username_input)
        
        password_layout = QHBoxLayout()
        password_label = QLabel("Password:")
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_input)
        
        login_layout.addLayout(username_layout)
        login_layout.addLayout(password_layout)
        login_group.setLayout(login_layout)
        main_layout.addWidget(login_group)
        
        # Target settings group
        target_group = QGroupBox("Target Settings")
        target_layout = QVBoxLayout()
        
        # Hashtag input
        hashtag_layout = QHBoxLayout()
        hashtag_label = QLabel("Target Hashtag:")
        self.hashtag_input = QLineEdit()
        hashtag_layout.addWidget(hashtag_label)
        hashtag_layout.addWidget(self.hashtag_input)
        
        # Followers threshold
        followers_layout = QHBoxLayout()
        followers_label = QLabel("Minimum Followers:")
        self.followers_input = QSpinBox()
        self.followers_input.setRange(0, 1000000)
        self.followers_input.setSingleStep(1000)
        self.followers_input.setValue(40000)
        followers_layout.addWidget(followers_label)
        followers_layout.addWidget(self.followers_input)
        
        # Message count input
        count_layout = QHBoxLayout()
        count_label = QLabel("Number of Messages to Send:")
        self.count_input = QSpinBox()
        self.count_input.setRange(1, 100)
        self.count_input.setValue(10)
        count_layout.addWidget(count_label)
        count_layout.addWidget(self.count_input)
        
        target_layout.addLayout(hashtag_layout)
        target_layout.addLayout(followers_layout)
        target_layout.addLayout(count_layout)
        target_group.setLayout(target_layout)
        main_layout.addWidget(target_group)
        
        # Message templates group
        message_group = QGroupBox("Message Templates")
        message_layout = QVBoxLayout()
        
        # Template selector and editor
        self.template_selector = QComboBox()
        self.template_selector.addItems(["Template 1", "Template 2", "Template 3", "Template 4"])
        self.template_selector.currentIndexChanged.connect(self.load_template)
        
        self.template_editor = QTextEdit()
        self.template_editor.setPlaceholderText("Enter message template here. Use {name} to insert username.")
        
        # Load default templates
        self.message_templates = [
            "Hey {name}, noticed your store and had a quick idea — I help brands like yours turn Instagram traffic into real e-commerce sales. Would love to show you how.",
            "Hi {name}, loved your page. Just wondering — do you have plans for an online store? I build slick e-commerce sites that convert.",
            "Hey {name}, I help brands like yours sell better with custom online stores. Thought I'd say hi and see if you're exploring that path!",
            "Hey {name}, I build clean, high-converting e-commerce websites. If you're ever planning to go online, I'd love to help out."
        ]
        
        # Set the first template
        self.template_editor.setText(self.message_templates[0])
        
        template_buttons_layout = QHBoxLayout()
        save_template_btn = QPushButton("Save Template")
        save_template_btn.clicked.connect(self.save_template)
        add_template_btn = QPushButton("Add Template")
        add_template_btn.clicked.connect(self.add_template)
        template_buttons_layout.addWidget(save_template_btn)
        template_buttons_layout.addWidget(add_template_btn)
        
        message_layout.addWidget(self.template_selector)
        message_layout.addWidget(self.template_editor)
        message_layout.addLayout(template_buttons_layout)
        message_group.setLayout(message_layout)
        main_layout.addWidget(message_group)
        
        # Action buttons
        button_layout = QHBoxLayout()
        self.start_button = QPushButton("Start Automation")
        self.start_button.clicked.connect(self.start_automation)
        self.start_button.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold;")
        
        self.stop_button = QPushButton("Stop")
        self.stop_button.clicked.connect(self.stop_automation)
        self.stop_button.setEnabled(False)
        self.stop_button.setStyleSheet("background-color: #f44336; color: white; font-weight: bold;")
        
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)
        main_layout.addLayout(button_layout)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        main_layout.addWidget(self.progress_bar)
        
        # Log display
        log_label = QLabel("Activity Log:")
        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)
        main_layout.addWidget(log_label)
        main_layout.addWidget(self.log_display)
        
        # Add initial log message
        self.log_message("Instagram Automation Tool ready. Enter your details and press Start.")
        
    def load_template(self, index):
        if 0 <= index < len(self.message_templates):
            self.template_editor.setText(self.message_templates[index])
    
    def save_template(self):
        current_index = self.template_selector.currentIndex()
        if 0 <= current_index < len(self.message_templates):
            template_text = self.template_editor.toPlainText()
            self.message_templates[current_index] = template_text
            self.log_message(f"Template {current_index + 1} saved.")
    
    def add_template(self):
        new_template = self.template_editor.toPlainText()
        template_number = len(self.message_templates) + 1
        self.message_templates.append(new_template)
        self.template_selector.addItem(f"Template {template_number}")
        self.template_selector.setCurrentIndex(template_number - 1)
        self.log_message(f"New template added as Template {template_number}.")
        
    def log_message(self, message):
        current_time = time.strftime("%H:%M:%S")
        log_entry = f"[{current_time}] {message}"
        self.log_display.append(log_entry)
        # Auto-scroll to the bottom
        self.log_display.moveCursor(self.log_display.textCursor().End)
    
    def start_automation(self):
        # Validate inputs
        if not self.username_input.text() or not self.password_input.text():
            QMessageBox.warning(self, "Input Error", "Please enter your Instagram username and password.")
            return
            
        if not self.hashtag_input.text():
            QMessageBox.warning(self, "Input Error", "Please enter a target hashtag.")
            return
        
        # Update UI state
        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.progress_bar.setValue(0)
        self.log_message("Starting Instagram automation...")
        
        # Start worker thread
        self.worker = InstagramWorker(
            username=self.username_input.text(),
            password=self.password_input.text(),
            hashtag=self.hashtag_input.text(),
            followers_threshold=self.followers_input.value(),
            message_templates=self.message_templates,
            message_count=self.count_input.value()
        )
        
        # Connect signals
        self.worker.update_signal.connect(self.log_message)
        self.worker.progress_signal.connect(self.progress_bar.setValue)
        self.worker.error_signal.connect(self.handle_error)
        self.worker.complete_signal.connect(self.handle_completion)
        
        # Start the worker
        self.worker.start()
    
    def stop_automation(self):
        if self.worker and self.worker.isRunning():
            reply = QMessageBox.question(
                self, 
                'Confirm Stop', 
                'Are you sure you want to stop the automation?',
                QMessageBox.Yes | QMessageBox.No, 
                QMessageBox.No
            )
            
            if reply == QMessageBox.Yes:
                self.log_message("Stopping automation... Please wait.")
                self.worker.stop()
    
    def handle_error(self, error_message):
        self.log_message(f"ERROR: {error_message}")
        QMessageBox.critical(self, "Error", error_message)
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
    
    def handle_completion(self):
        self.log_message("Automation completed!")
        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = InstagramAutomationApp()
    window.show()
    sys.exit(app.exec_())
