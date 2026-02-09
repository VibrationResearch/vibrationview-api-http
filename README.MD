# VibrationVIEW HTTP API

This repository contains parameter JSON templates for VibrationVIEW test modes, used by client applications to retrieve real-time test data via the VibrationVIEW HTTP interface.

## Overview

Client code retrieves `param.json` files from `http://localhost/templates/html/param.json` to access test parameters for the currently active VibrationVIEW test mode. The JSON files are built using PARAM codes as documented in the VibrationVIEW manual.

## Installation

Copy the test mode folders from this repository to `c:\VibrationVIEW\Templates\`:

```
xcopy /E /I FDR "c:\VibrationVIEW\Templates\FDR"
xcopy /E /I Random "c:\VibrationVIEW\Templates\Random"
xcopy /E /I Shock "c:\VibrationVIEW\Templates\Shock"
xcopy /E /I Sine "c:\VibrationVIEW\Templates\Sine"
xcopy /E /I "System Check" "c:\VibrationVIEW\Templates\System Check"
xcopy /E /I Transient "c:\VibrationVIEW\Templates\Transient"
```

After installation, the file structure should be:

```
c:\VibrationVIEW\Templates\
├── FDR\
│   └── html\
│       └── param.json
├── Random\
│   └── html\
│       └── param.json
├── Shock\
│   └── html\
│       └── param.json
├── Sine\
│   └── html\
│       └── param.json
├── System Check\
│   └── html\
│       └── param.json
└── Transient\
    └── html\
        └── param.json
```

## Test Mode Templates

Each test mode has its own `param.json` template located in `{TestMode}/html/param.json`:

| Test Mode | Path | Description |
|-----------|------|-------------|
| Sine | `c:\VibrationVIEW\Templates\Sine\html\param.json` | Sine vibration testing |
| Random | `c:\VibrationVIEW\Templates\Random\html\param.json` | Random vibration testing |
| Shock | `c:\VibrationVIEW\Templates\Shock\html\param.json` | Shock vibration testing |
| FDR | `c:\VibrationVIEW\Templates\FDR\html\param.json` | Field Data Replication |
| System Check | `c:\VibrationVIEW\Templates\System Check\html\param.json` | System check |
| Transient | `c:\VibrationVIEW\Templates\Transient\html\param.json` | Transient capture |

**Note:** The `param.json` templates are hard coded to 32 channels. Edit the `param.json` files to expand as required.

### VECTOR Interface

A `[VECTOR]` interface is also available for retrieving trace data in HTML format (not JSON). Create a `vectors.html` file in the test mode template folder (see [Test Mode Templates](#test-mode-templates) above):

Example `vectors.html` content for Sine mode:
```html
[VECTOR:Header,Units,Frequency,Demand,Control]
```

Example `vectors.html` content for Random, Shock, FDR, and Transient modes:
```html
[VECTOR:Header,Units,Frequency,FreqDemand,FreqControl]
```

This returns HTML table data for the specified traces.
```
http://localhost/templates/html/vectors.html
```
See VibrationVIEW Help Manual: Reports and Forms > Report Vectors for available vector options.

## REST API Control Commands

The following control commands are available via the VibrationVIEW HTTP interface. Commands are issued by navigating to `/control/?{command}`.

### Authentication

If user authentication is enabled in VibrationVIEW Web Server settings, use HTTP Basic Authentication:

```bash
curl -u username:password http://localhost/control/?{command}
```

Example with username `Control` and password `control`:
```bash
curl -u Control:control http://localhost/control/?resume
```

**Note:** VibrationVIEW uses HTTP (not HTTPS). All traffic, including credentials, is transmitted in plain text. Use only on trusted networks. See [VibrationVIEW-API-REST](https://github.com/VibrationResearch/VibrationVIEW-API-REST) for a complete Flask solution including HTTPS.

### Test Control

| Command | Endpoint | Description |
|---------|----------|-------------|
| Run | `/control/?run` | Start test from the beginning |
| Resume | `/control/?resume` | Resume or restart the test |
| Stop | `/control/?stop` | Stop the current test |
| Save | `/control/?save` | Save current test data |
| Status | `/control/?status` | Get test status |

### Shaker Control

| Command | Endpoint | Description |
|---------|----------|-------------|
| Shaker Off | `/control/?shakeroff` | Turn off shaker (powersave) |
| Shaker On | `/control/?shakeron` | Turn on shaker (powersave) |

### Menu Command

| Command | Endpoint | Description |
|---------|----------|-------------|
| Menu | `/control/?menu={id}` | Execute menu command by ID |

Use the menu command to change the active test mode before issuing mode-specific controls:

| Menu ID | Constant | Test Mode |
|---------|----------|-----------|
| 32828 | `ID_TEST_SINE` | Sine |
| 32829 | `ID_TEST_SYSTEMCHECK` | System Check |
| 32830 | `ID_TEST_RANDOM` | Random |
| 32832 | `ID_TEST_SHOCK` | Shock |
| 32833 | `ID_TEST_DATAREPLAY` | Field Data Replication (FDR) |
| 32918 | `ID_TEST_TRANSIENT` | Transient |

Example — switch to Random mode before running a Random test:
```bash
curl http://localhost/control/?menu=32830
curl http://localhost/control/?run
```

### Test Schedule Level

| Command | Endpoint | Description |
|---------|----------|-------------|
| Test Previous | `/control/?testprevious` | Navigate to previous test schedule level |
| Test Advance | `/control/?testadvance` | Advance to next test schedule level |

### Load Test Profile

Load a test profile by navigating to `/profiles/{filename}`:

| Command | Endpoint | Description |
|---------|----------|-------------|
| Load Profile | `/profiles/{profile}.vsp` | Load a Sine test profile |
| Load Profile | `/profiles/{profile}.vrp` | Load a Random test profile |
| Load Profile | `/profiles/{profile}.vkp` | Load a Shock test profile |
| Load Profile | `/profiles/{profile}.vfp` | Load an FDR test profile |

Example: `/profiles/mytest.vsp` loads the Sine profile named "mytest.vsp", located in c:\VibrationVIEW\Profiles\mytest.vsp.

### Sine Test Controls

These controls are available when running Sine tests (TestType = 1):

| Command | Endpoint | Description |
|---------|----------|-------------|
| Step Amplitude Down | `/control/?stepampdown` | Decrease amplitude by one step |
| Step Amplitude Up | `/control/?stepampup` | Increase amplitude by one step |
| Step Frequency Down | `/control/?stepdown` | Decrease frequency by one step |
| Step Frequency Up | `/control/?stepup` | Increase frequency by one step |
| Sweep Frequency Down | `/control/?sweepdown` | Sweep frequency downward |
| Sweep Frequency Up | `/control/?sweepup` | Sweep frequency upward |
| Hold Frequency | `/control/?sweephold` | Hold at current frequency |
| Dwell | `/control/?dwell` | Dwell at current frequency |
| Set Output | `/control/?output={value}` | Set amplitude scaling factor |
| Set Sweep Rate | `/control/?sweep={value}` | Set sweep rate scaling factor |

### Navigation Endpoints

| Endpoint | Description |
|----------|-------------|
| `/data/` | Data browser |
| `/templates/` | Report templates |
| `/profiles/` | Test profile selection |
| `/view_screen.html` | View VibrationVIEW screen (screenshot) |

## PARAM Code Reference

PARAM codes use the format `[PARAM:ParameterName]` and are replaced with actual values by VibrationVIEW when the template is served.

### Common Parameters (All Test Modes)

| PARAM Code | Description |
|------------|-------------|
| `[PARAM:TestType]` | Type of this test |
| `[PARAM:StopCode]` | Stop Code |
| `[PARAM:Demand]` | Demand Acceleration |
| `[PARAM:Output]` | Output level |
| `[PARAM:Control]` | Control level |
| `[PARAM:Time]` | Data was saved |
| `[PARAM:CurrentLevel]` | Current schedule level index |
| `[PARAM:Modifier]` | Schedule Modifier |
| `[PARAM:LevelTime]` | Level Elapsed Time |
| `[PARAM:LevelDuration]` | Duration of current level |
| `[PARAM:TestTitle]` | Title |
| `[PARAM:StartTime]` | Test was started |

### Sine-Specific Parameters

| PARAM Code | Description |
|------------|-------------|
| `[PARAM:DemandAccel]` | Demand - Acceleration |
| `[PARAM:DemandDisplacement]` | Demand - Displacement |
| `[PARAM:Frequency]` | Output - Frequency |
| `[PARAM:CtrlVel]` | Control - Velocity |
| `[PARAM:CtrlAccel]` | Control - Acceleration |
| `[PARAM:CtrlDisp]` | Control - Displacement |
| `[PARAM:SystemGain]` | Level - System Gain |
| `[PARAM:RunMaxSystemGain]` | Limit - Run system gain limit |

### Random-Specific Parameters

| PARAM Code | Description |
|------------|-------------|
| `[PARAM:DemandAcceleration]` | Demand Acceleration RMS |
| `[PARAM:DemandVelocityRMS]` | Demand Velocity RMS |
| `[PARAM:ControlVelocityRMS]` | Control Velocity RMS |
| `[PARAM:ControlDisplacement]` | Control Displacement |
| `[PARAM:RunSystemGainLimit]` | Run system gain limit |

### Shock-Specific Parameters

| PARAM Code | Description |
|------------|-------------|
| `[PARAM:OutputRMS]` | Output RMS level |
| `[PARAM:ControlVelocity]` | Control Velocity |
| `[PARAM:ControlDisplacement]` | Control Displacement |
| `[PARAM:Width]` | Pulse width |
| `[PARAM:Type]` | Shock type |
| `[PARAM:Polarity]` | Pulse polarity |
| `[PARAM:Pulses]` | Number of pulses |
| `[PARAM:NumberPulsesRun]` | Pulses executed |

### Transient-Specific Parameters

| PARAM Code | Description |
|------------|-------------|
| `[PARAM:Edge]` | Trigger edge |
| `[PARAM:Trigger]` | Trigger source |

### FDR-Specific Parameters

| PARAM Code | Description |
|------------|-------------|
| `[PARAM:PercentRMSError]` | Percent RMS error |

### Channel Parameters

Channel data is available for up to 512 channels. Replace `N` with channel number (1-512):

| PARAM Code | Description |
|------------|-------------|
| `[PARAM:ChNName]` | Channel Name |
| `[PARAM:ChNAccel]` | Acceleration |
| `[PARAM:ChNVel]` | Velocity |
| `[PARAM:ChNDisp]` | Displacement |
| `[PARAM:ChNPhase%g]` | Phase (Sine) |
| `[PARAM:ChN]` | Acceleration (Random/FDR) |
| `[PARAM:ibRMSN]` | In-band RMS (Random) |
| `[PARAM:ChNPeak]` | Peak value |
| `[PARAM:ChNKurtosis]` | Kurtosis (Random/FDR) |

## Example Usage

### Fetching Test Parameters

```javascript
fetch('http://localhost/templates/html/param.json')
  .then(response => response.json())
  .then(data => {
    console.log('Test Type:', data.vvTestType);
    console.log('Current Level:', data.vvCurrentLevel);
    console.log('Elapsed Time:', data.vvTime);
  });
```

### Controlling a Test

```javascript
// Stop the test
fetch('/control/?stop');

// Resume the test
fetch('/control/?resume');

// Step frequency up (Sine only)
fetch('/control/?stepup');
```

## File Structure

```
vibrationview-api-http/
├── LICENSE
├── README.MD
├── FDR/
│   └── html/
│       ├── param.json
│       └── vectors.html
├── Random/
│   └── html/
│       ├── param.json
│       └── vectors.html
├── Shock/
│   └── html/
│       ├── param.json
│       └── vectors.html
├── Sine/
│   └── html/
│       ├── param.json
│       └── vectors.html
├── System Check/
│   └── html/
│       └── param.json
├── Transient/
│   └── html/
│       ├── param.json
│       └── vectors.html
└── tests/
    ├── requirements.txt
    └── test_vibrationview_api.py
```

## Testing

Run pytest tests to verify the VibrationVIEW HTTP interface:

```bash
cd tests
pip install -r requirements.txt
pytest test_vibrationview_api.py -v
```

**Prerequisites:**
- VibrationVIEW running (with controller or in demo mode)
- Web Server enabled in VibrationVIEW settings
- Templates installed in `c:\VibrationVIEW\Templates\`
- Update `AUTH` credentials in test file if needed

## VibrationVIEW Software Requirements

### PC System Requirements

| Component | Recommended | Minimum |
|-----------|-------------|---------|
| Operating System | Windows 11 (64-bit) |
| Monitor | 24-inch LCD | 12-inch or larger, 1024x768 minimum |
| Storage | 180GB or more | 16GB (32-bit) / 20GB (64-bit) |
| Network | Gigabit Ethernet (dedicated port) | 10/100/1000 Ethernet |
| Graphics | Integrated/dedicated GPU, 128MB+ VRAM | Integrated/dedicated GPU, 64MB+ VRAM |

### Compatible Hardware Controllers

- **ObserVR1000** - portable vibration controller
- **VR9500** - vibration controller
- **VR9700** - Next Generation vibration controller for low to medium-channel-count setups
- **VR10500** - High-performance vibration controller (up to 512 inputs)

Controllers connect via Ethernet with no special PC drivers required.

### Required Software Options

#### VR9603 - Web & Email Notifications

Requirements for HTTP API access:
- **With hardware controller:** VR9603 software add-on license required
- **Demonstration mode:** VibrationVIEW running in demo mode, no additional license required

**Web Server Features:**
- Remote control of vibration shaker tests from mobile devices or web browsers
- Select, start, and stop tests via web interface
- Sine test controls: change sweep direction, amplitude, or hold frequency remotely
- Access web interface anytime during vibration tests

### Test Modes

| Mode | Description |
|------|-------------|
| Sine | Swept/fixed-frequency sine tests with acceleration, velocity, and displacement control |
| Random | Spectral-shaped Gaussian amplitude distribution random vibration |
| Shock | Classical shock pulses and user-defined/SRS-synthesized transient pulses |
| SRS | Shock Response Spectrum testing |
| FDR | Field Data Replication - reproduces recorded acceleration waveforms |
| Transient | Transient capture for shock event recording |
| Sine-on-Random | Mixed-mode testing |
| Random-on-Random | Controlled spectrum testing |
| Sine-on-Sine | Up to 32 simultaneous sine tones |
| Earthquake | IEEE 344 standard support |

### Advanced Features

- **iDOF** (Instant Degrees of Freedom) - Prevents over/under-testing
- **FDS** (Fatigue Damage Spectrum) - Measures product fatigue and calculates lifespan
- **Kurtosion** - Reintroduces high acceleration peaks to random profiles
- **TruDAC** - Breaks ground path between controller and amplifier
- **TruClip** - Reduces high sigma peaks in random acceleration/velocity/displacement

## Reference

- [VibrationVIEW Software](https://vibrationresearch.com/software/vibrationview/)
- [VibrationVIEW Download](https://vibrationresearch.com/download-demo/)
- [Web Server Feature](https://vibrationresearch.com/vibrationview/web-server/)
- [Web & Email Option Setup Instructions](https://vibrationresearch.com/webinar/web-email-option-version-11/)
- VibrationVIEW Manual (or Help File)
  - Reports and Forms 
      - Report Parameters - PARAM codes reference
