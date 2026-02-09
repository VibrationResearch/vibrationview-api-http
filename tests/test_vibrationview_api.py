"""
VibrationVIEW HTTP API Tests

Prerequisites:
- VibrationVIEW running (with controller or in demo mode)
- Web Server enabled in VibrationVIEW settings
- Templates installed in c:\VibrationVIEW\Templates\

Run with: pytest tests/test_vibrationview_api.py -v
"""
import pytest
import requests

BASE_URL = "http://localhost"
AUTH = ("Control", "control")  # Update credentials as needed

# Menu IDs for switching test modes via /control/?menu={id}
ID_TEST_SINE = 32828
ID_TEST_SYSTEMCHECK = 32829
ID_TEST_RANDOM = 32830
ID_TEST_SHOCK = 32832
ID_TEST_DATAREPLAY = 32833
ID_TEST_TRANSIENT = 32918


# ============================================================================
# param.json Tests
# ============================================================================

class TestParamJson:
    """Test param.json templates for each test mode"""

    def test_sine_param_json(self):
        """Test Sine param.json returns valid JSON with no unresolved PARAM errors"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_SINE}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/param.json", auth=AUTH)
        assert r.status_code == 200
        assert "ERROR:[PARAM:" not in r.text, "Response contains unresolved PARAM errors"
        data = r.json()
        assert data["vvTestType"] == "Sine"

    def test_random_param_json(self):
        """Test Random param.json returns valid JSON with no unresolved PARAM errors"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_RANDOM}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/param.json", auth=AUTH)
        assert r.status_code == 200
        assert "ERROR:[PARAM:" not in r.text, "Response contains unresolved PARAM errors"
        data = r.json()
        assert data["vvTestType"] == "Random"

    def test_shock_param_json(self):
        """Test Shock param.json returns valid JSON with no unresolved PARAM errors"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_SHOCK}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/param.json", auth=AUTH)
        assert r.status_code == 200
        assert "ERROR:[PARAM:" not in r.text, "Response contains unresolved PARAM errors"
        data = r.json()
        assert data["vvTestType"] == "Shock"

    def test_fdr_param_json(self):
        """Test FDR param.json returns valid JSON with no unresolved PARAM errors"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_DATAREPLAY}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/param.json", auth=AUTH)
        assert r.status_code == 200
        assert "ERROR:[PARAM:" not in r.text, "Response contains unresolved PARAM errors"
        data = r.json()
        assert data["vvTestType"] == "Field Data Replication"

    def test_system_check_param_json(self):
        """Test System Check param.json returns valid JSON with no unresolved PARAM errors"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_SYSTEMCHECK}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/param.json", auth=AUTH)
        assert r.status_code == 200
        assert "ERROR:[PARAM:" not in r.text, "Response contains unresolved PARAM errors"
        data = r.json()
        assert data["vvTestType"] == "System Check"

    def test_transient_param_json(self):
        """Test Transient param.json returns valid JSON with no unresolved PARAM errors"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_TRANSIENT}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/param.json", auth=AUTH)
        assert r.status_code == 200
        assert "ERROR:[PARAM:" not in r.text, "Response contains unresolved PARAM errors"
        data = r.json()
        assert data["vvTestType"] == "Transient Capture"


# ============================================================================
# vectors.html Tests
# ============================================================================

class TestVectorsHtml:
    """Test vectors.html templates for each test mode"""

    def test_sine_vectors_html(self):
        """Test Sine vectors.html returns HTML with valid first row"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_SINE}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/vectors.html", auth=AUTH)
        assert r.status_code == 200
        assert len(r.text) > 0
        first_row = r.text.split("</TR>")[0]
        assert "Invalid" not in first_row, "First row contains Invalid vector data"

    def test_random_vectors_html(self):
        """Test Random vectors.html returns HTML with valid first row"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_RANDOM}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/vectors.html", auth=AUTH)
        assert r.status_code == 200
        assert len(r.text) > 0
        first_row = r.text.split("</TR>")[0]
        assert "Invalid" not in first_row, "First row contains Invalid vector data"

    def test_shock_vectors_html(self):
        """Test Shock vectors.html returns HTML with valid first row"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_SHOCK}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/vectors.html", auth=AUTH)
        assert r.status_code == 200
        assert len(r.text) > 0
        first_row = r.text.split("</TR>")[0]
        assert "Invalid" not in first_row, "First row contains Invalid vector data"

    def test_fdr_vectors_html(self):
        """Test FDR vectors.html returns HTML with valid first row"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_DATAREPLAY}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/vectors.html", auth=AUTH)
        assert r.status_code == 200
        assert len(r.text) > 0
        first_row = r.text.split("</TR>")[0]
        assert "Invalid" not in first_row, "First row contains Invalid vector data"

    def test_transient_vectors_html(self):
        """Test Transient vectors.html returns HTML with valid first row"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_TRANSIENT}", auth=AUTH)
        r = requests.get(f"{BASE_URL}/templates/html/vectors.html", auth=AUTH)
        assert r.status_code == 200
        assert len(r.text) > 0
        first_row = r.text.split("</TR>")[0]
        assert "Invalid" not in first_row, "First row contains Invalid vector data"


# ============================================================================
# Test Control Commands
# ============================================================================

class TestControlCommands:
    """Test control commands

    Note: These commands are only tested for acceptance (HTTP 200).
    To validate operation, run individually and verify VibrationVIEW response.
    """

    def setup_method(self):
        """Ensure in Sine test mode before each test"""
        requests.get(f"{BASE_URL}/control/?menu={ID_TEST_SINE}", auth=AUTH)

    def test_status(self):
        """Test status command"""
        r = requests.get(f"{BASE_URL}/control/?status", auth=AUTH)
        assert r.status_code == 200

    def test_run(self):
        """Test run command - start test from beginning"""
        r = requests.get(f"{BASE_URL}/control/?run", auth=AUTH)
        assert r.status_code == 200
        r = requests.get(f"{BASE_URL}/control/?stop", auth=AUTH)

    def test_resume(self):
        """Test resume command - resume or restart test"""
        r = requests.get(f"{BASE_URL}/control/?resume", auth=AUTH)
        assert r.status_code == 200
        r = requests.get(f"{BASE_URL}/control/?stop", auth=AUTH)

    def test_stop(self):
        """Test stop command"""
        r = requests.get(f"{BASE_URL}/control/?stop", auth=AUTH)
        assert r.status_code == 200

    def test_save(self):
        """Test save command"""
        r = requests.get(f"{BASE_URL}/control/?save", auth=AUTH)
        assert r.status_code == 200

    def test_run_invalid_auth(self):
        """Test run command with invalid authentication is rejected"""
        r = requests.get(f"{BASE_URL}/control/?run", auth=("invalid", "invalid"))
        assert r.status_code == 401


# ============================================================================
# Shaker Control Commands
# ============================================================================

class TestShakerControlCommands:
    """Test shaker control commands (powersave)

    Note: These commands are only tested for acceptance (HTTP 200).
    To validate operation, run individually and verify VibrationVIEW response.

    Requires VibrationVIEW configuration:
        Config > Remote Inputs > AUX Outputs: set AUX Output 1 to "Shaker Power"
    """

    def test_shaker_off(self):
        """Test shakeroff command"""
        r = requests.get(f"{BASE_URL}/control/?shakeroff", auth=AUTH)
        assert r.status_code == 200

    def test_shaker_on(self):
        """Test shakeron command"""
        r = requests.get(f"{BASE_URL}/control/?shakeron", auth=AUTH)
        assert r.status_code == 200


# ============================================================================
# Test Schedule Level Commands
# ============================================================================

class TestScheduleLevelCommands:
    """Test schedule level commands"""

    def test_test_advance(self):
        """Test testadvance command"""
        r = requests.get(f"{BASE_URL}/control/?testadvance", auth=AUTH)
        assert r.status_code == 200

    def test_test_previous(self):
        """Test testprevious command"""
        r = requests.get(f"{BASE_URL}/control/?testprevious", auth=AUTH)
        assert r.status_code == 200


# ============================================================================
# Sine Test Control Commands
# ============================================================================

class TestSineControlCommands:
    """Test Sine-specific control commands (TestType = 1)

    Note: These commands are only tested for acceptance (HTTP 200).
    To validate operation, run individually and verify VibrationVIEW response.
    """

    def test_step_amplitude_down(self):
        """Test stepampdown command"""
        r = requests.get(f"{BASE_URL}/control/?stepampdown", auth=AUTH)
        assert r.status_code == 200

    def test_step_amplitude_up(self):
        """Test stepampup command"""
        r = requests.get(f"{BASE_URL}/control/?stepampup", auth=AUTH)
        assert r.status_code == 200

    def test_step_frequency_down(self):
        """Test stepdown command"""
        r = requests.get(f"{BASE_URL}/control/?stepdown", auth=AUTH)
        assert r.status_code == 200

    def test_step_frequency_up(self):
        """Test stepup command"""
        r = requests.get(f"{BASE_URL}/control/?stepup", auth=AUTH)
        assert r.status_code == 200

    def test_sweep_frequency_down(self):
        """Test sweepdown command"""
        r = requests.get(f"{BASE_URL}/control/?sweepdown", auth=AUTH)
        assert r.status_code == 200

    def test_sweep_frequency_up(self):
        """Test sweepup command"""
        r = requests.get(f"{BASE_URL}/control/?sweepup", auth=AUTH)
        assert r.status_code == 200

    def test_hold_frequency(self):
        """Test sweephold command"""
        r = requests.get(f"{BASE_URL}/control/?sweephold", auth=AUTH)
        assert r.status_code == 200

    def test_dwell(self):
        """Test dwell command"""
        r = requests.get(f"{BASE_URL}/control/?dwell", auth=AUTH)
        assert r.status_code == 200

    def test_set_output(self):
        """Test output command with value"""
        r = requests.get(f"{BASE_URL}/control/?output=1.25", auth=AUTH)
        assert r.status_code == 200

    def test_set_sweep_rate(self):
        """Test sweep command with value"""
        r = requests.get(f"{BASE_URL}/control/?sweep=0.5", auth=AUTH)
        assert r.status_code == 200


# ============================================================================
# Navigation Endpoints
# ============================================================================

class TestNavigationEndpoints:
    """Test navigation endpoints"""

    def test_data_browser(self):
        """Test /data/ endpoint"""
        r = requests.get(f"{BASE_URL}/data/", auth=AUTH)
        assert r.status_code == 200

    def test_templates(self):
        """Test /templates/ endpoint"""
        r = requests.get(f"{BASE_URL}/templates/", auth=AUTH)
        assert r.status_code == 200

    def test_profiles(self):
        """Test /profiles/ endpoint"""
        r = requests.get(f"{BASE_URL}/profiles/", auth=AUTH)
        assert r.status_code == 200

    def test_view_screen(self):
        """Test /view_screen.html endpoint"""
        r = requests.get(f"{BASE_URL}/view_screen.html", auth=AUTH)
        assert r.status_code == 200


# ============================================================================
# Menu Command
# ============================================================================

class TestMenuCommand:
    """Test menu command"""

    def test_menu_command(self):
        """Test menu command with Sine test mode ID"""
        r = requests.get(f"{BASE_URL}/control/?menu={ID_TEST_SINE}", auth=AUTH)
        assert r.status_code == 200
        r = requests.get(f"{BASE_URL}/templates/html/param.json", auth=AUTH)
        assert r.status_code == 200
        assert "ERROR:[PARAM:" not in r.text, "Response contains unresolved PARAM errors"
        data = r.json()
        assert data["vvTestType"] == "Sine"
