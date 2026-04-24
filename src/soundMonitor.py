import sys
import numpy as np
import requests
import sounddevice as sd
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QTabWidget, QPushButton, QMessageBox, QApplication)
from PyQt6.QtCore import pyqtSignal, QTimer, Qt
import traceback
import time

# Import Setup Utilities
from appSetup import discover_audio_devices, load_initial_configuration

# Import Tabs
from tabs.mainTab import MainTab
from tabs.visualWarningTab import VisualWarningTab
from tabs.optionsTab import OptionsTab
import configHandler
import threading


class micMonitorWindow(QMainWindow):
    """
    Main application window for the Microphone Guardian.
    Manages UI, audio stream, configuration, and interactions between tabs.
    """
    warning_needed = pyqtSignal()
    volume_level_updated = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Microphone Guardian")
        self.setGeometry(500, 120, 400, 300)

        # --- Internal State ---
        self.stream = None
        self._current_gain = 100
        self._current_threshold = 50 
        self._trigger_enabled = True
        self._mute_enabled = False
        self.samplerate = 44100 
        self.inputDevice = None
        self.outputDevice = None

        self._last_webhook_time = 0
        self._webhook_url = ""
        self._webhook_interval_enabled = False
        self._webhook_interval_seconds = 60

        # --- Device Discovery ---
        self.inputDevices, self.outputDevices, device_error = discover_audio_devices()
        if device_error:
            QTimer.singleShot(0, lambda: QMessageBox.critical(self, "Audio Device Error", device_error))
            self.inputDevices = []
            self.outputDevices = []

        # --- Load Configuration ---
        self.config = load_initial_configuration() 
        initial_main_settings = self.config['main']
        initial_visual_settings = self.config['visual']
        initial_options_settings = self.config['options']
        initial_devices_settings = self.config['devices']
        status_message = self.config['status_message']

        # --- Instantiate Tab Widgets ---
        self.mainTab = MainTab(configData=initial_main_settings, parent=self)
        self.visualWarningTab = VisualWarningTab(
            targetWidget=self,
            configData=initial_visual_settings,
            parent=self
        )

        self.optionsTab = OptionsTab(
            config_options=initial_options_settings,
            config_devices=initial_devices_settings,
            parent=self
        )

        # --- Status Label ---
        self.feedbackLabel = QLabel(status_message)
        self.feedbackLabel.setFixedHeight(20)

        # --- Tabs Setup ---
        self.tab_widget = QTabWidget()
        self.tab_widget.addTab(self.mainTab, "Main")
        self.tab_widget.addTab(self.optionsTab, "Options")
        self.tab_widget.addTab(self.visualWarningTab, "Visual Warning")

        # --- Main Layout ---
        centralWidget = QWidget()
        centralLayout = QVBoxLayout(centralWidget)
        centralLayout.addWidget(self.tab_widget)

        buttonsLayout = QHBoxLayout()
        buttonsLayout.addWidget(self.feedbackLabel)
        buttonsLayout.addStretch()
        self.saveButton = QPushButton("Save Settings")
        self.cancelButton = QPushButton("Cancel Changes")
        self.saveButton.setEnabled(True)
        self.cancelButton.setEnabled(True)
        buttonsLayout.addWidget(self.saveButton)
        buttonsLayout.addWidget(self.cancelButton)
        centralLayout.addLayout(buttonsLayout)

        self.setCentralWidget(centralWidget)

        # --- Connections ---
        self.warning_needed.connect(self.handle_warning_trigger)
        self.volume_level_updated.connect(self._handle_volume_update)

        self.mainTab.gain_changed.connect(self._update_thread_safe_params)
        self.mainTab.threshold_changed.connect(self._update_thread_safe_params)
        self.mainTab.trigger_enabled_changed.connect(self._update_thread_safe_params)
        self.mainTab.mute_enabled_changed.connect(self._update_thread_safe_params)
        self.optionsTab.settingsChanged.connect(self._handle_options_tab_changed)
        self.saveButton.clicked.connect(self.updateConfigs)
        self.cancelButton.clicked.connect(self.retrieveConfigs)

        # --- Final Initialization ---
        self._update_thread_safe_params() 
        self._update_webhook_params() 

        # Start stream based on loaded config
        self.inputDevice = initial_devices_settings.get('inputDevice')
        self.outputDevice = initial_devices_settings.get('outputDevice')
        if self.inputDevice and self.inputDevices:
            self.restartInput()
        elif not self.inputDevices:
            self.feedbackLabel.setText("Status: No input devices found. Cannot start monitoring.")
        else:
            self.feedbackLabel.setText("Status: Select an input device in Options.")


    def _handle_options_tab_changed(self):
        """Handles the settingsChanged signal from the OptionsTab."""
        pass


    def _update_webhook_params(self):
        """Reads webhook settings from OptionsTab and updates internal state."""
        pass


    def _update_status_label(self, message):
        """Slot to update the feedback label text."""
        pass


    def updateConfigs(self):
        """
        Gathers current settings from all tabs and saves them using configHandler.
        """
        pass


    def retrieveConfigs(self):
        """
        Loads settings from the configuration file and re-applies them to the UI,
        effectively cancelling any unsaved user changes by recreating tabs.
        """
        pass


    def _find_device_index_by_name(self, device_name, device_list):
        """Finds the index of a device in a list by its name."""
        pass

    def _get_device_default_samplerate(self, device_index, kind='input'):
        """Queries a device for its default sample rate."""
        pass


    def _update_thread_safe_params(self):
        """
        Updates internal copies of gain, threshold, trigger enable, mute enable.
        """
        pass


    def stop_stream(self):
        """Stops and closes the active audio input stream."""
        pass


    def restartInput(self):
        """
        Stops existing stream, finds device index by name, queries sample rate,
        and starts a new InputStream.
        """
        pass


    def ListenToMic(self, indata, frames, callback_time_info, status):
        """Audio callback function (executed in a separate thread)."""
        pass

    def _send_webhook_request(self, url):
        """Sends a GET request to the specified URL (runs in a separate thread)."""
        pass

    def _handle_volume_update(self, level):
        """Updates the volume bar in the MainTab (GUI thread)."""
        pass

    def handle_warning_trigger(self):
        """Handles visual and audio warnings (GUI thread)."""
        pass

    def closeEvent(self, event):
        """Handles the window closing event."""
        pass

if __name__ == "__main__":
    if hasattr(Qt.ApplicationAttribute, 'AA_EnableHighDpiScaling'):
        QApplication.setAttribute(Qt.ApplicationAttribute.AA_EnableHighDpiScaling, True)
    if hasattr(Qt.ApplicationAttribute, 'AA_UseHighDpiPixmaps'):
        QApplication.setAttribute(Qt.ApplicationAttribute.AA_UseHighDpiPixmaps, True)

    try:
        print("Starting Microphone Guardian...")
        app = QApplication(sys.argv)
        listenerWindow = micMonitorWindow()
        listenerWindow.show()
        exit_code = app.exec()
    except Exception as e:
        print(f"\nFATAL ERROR during application startup or execution: {e}")
        traceback.print_exc()
        try:
            msgBox = QMessageBox()
            msgBox.setIcon(QMessageBox.Icon.Critical)
            msgBox.setWindowTitle("Fatal Error")
            msgBox.setText(f"A fatal error occurred:\n{e}\n\nSee console for details.")
            msgBox.setStandardButtons(QMessageBox.StandardButton.Ok)
            msgBox.exec()
        except Exception as msg_e:
            print(f"Could not display error message box: {msg_e}")
        exit_code = 1
    finally:
        print(f"Exiting with code {exit_code if 'exit_code' in locals() else 1}.")
        sys.exit(exit_code if 'exit_code' in locals() else 1)