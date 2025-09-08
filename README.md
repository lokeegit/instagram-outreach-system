# Instagram Outreach Automator

A desktop application built with Python and PyQt5 to automate Instagram direct messaging for outreach. This tool finds potential leads by searching for a specific hashtag, filters them based on their follower count, and sends them a personalized message from a list of customizable templates.

![App Screenshot](https://i.imgur.com/placeholder.png)
*(**Note**: Replace the link above with a screenshot of the application running.)*

---

## Features

-   **Graphical User Interface (GUI):** A clean and easy-to-use interface built with PyQt5.
-   **Hashtag Targeting:** Finds users who have recently posted using a specific hashtag.
-   **Follower Filtering:** Only sends messages to users who meet a minimum follower threshold.
-   **Customizable Message Templates:**
    -   Create, save, and switch between multiple message templates.
    -   Use the `{name}` placeholder to automatically insert the recipient's username for personalization.
-   **Controlled Outreach:** Specify the exact number of messages you want to send in a session.
-   **Real-time Logging:** An activity log displays the bot's actions, successes, and errors in real-time with timestamps.
-   **Progress Tracking:** A progress bar shows the status of the current outreach campaign.
-   **Safe Operation:**
    -   Includes randomized delays between actions to mimic human behavior and reduce the risk of detection.
    -   Handles common API errors and pauses execution when rate-limited by Instagram.
    -   Ability to safely stop the automation at any time with a confirmation prompt.

---

## Tech Stack

-   **Python 3**
-   **PyQt5:** For the graphical user interface.
-   **instagrapi:** A powerful library for interacting with the Instagram private API.

---

## ⚠️ Important Disclaimer

**Use this tool at your own risk.** Automating interactions on Instagram is against their [Terms of Service](https://help.instagram.com/581066165581870). Using this script can result in your account being temporarily restricted, action-blocked, or permanently banned. It is highly recommended to:

-   Use this tool with a secondary or "burner" account, not your primary one.
-   Start with a low number of messages and long delays to warm up the account.
-   Avoid running the tool for extended periods.

The developer assumes no liability for any consequences that may arise from the use of this software.

---

## Setup and Installation

### Prerequisites

-   Python 3.8 or newer
-   `pip` (Python package installer)

### Installation Steps

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
    cd your-repository-name
    ```

2.  **Create and activate a virtual environment (recommended):**
    -   On Windows:
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install the required packages:**
    Create a file named `requirements.txt` in the project directory and add the following lines:
    ```
    PyQt5
    instagrapi
    ```
    Then, run the following command to install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

---

## How to Use

1.  **Run the application:**
    ```bash
    python instaoutreach.py
    ```

2.  **Enter Your Credentials:**
    -   Fill in your Instagram **Username** and **Password**.

3.  **Configure Target Settings:**
    -   **Target Hashtag:** Enter the hashtag you want to target (without the `#`).
    -   **Minimum Followers:** Set the minimum number of followers a user must have to receive a message.
    -   **Number of Messages to Send:** Specify the maximum number of DMs the bot should send in the session.

4.  **Manage Message Templates:**
    -   Use the dropdown menu to select a template.
    -   Edit the text in the message box. Use `{name}` where you want the user's username to appear.
    -   Click **Save Template** to update the currently selected template.
    -   To add a new one, type your message and click **Add Template**.

5.  **Start the Automation:**
    -   Click the green **Start Automation** button.
    -   Monitor the **Activity Log** to see the bot's progress.

6.  **Stop the Automation:**
    -   Click the red **Stop** button at any time to gracefully halt the process. The bot will finish its current action before stopping.

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.
