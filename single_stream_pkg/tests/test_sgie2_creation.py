import sys
import unittest
from io import StringIO
from unittest.mock import MagicMock, mock_open, patch


# Stubs for heavy/optional dependencies so the module can be imported in a
# plain unit-test environment without ROS2, GStreamer, DeepStream, etc.
class DummyNode:
    def __init__(self, name): pass
    def declare_parameter(self, name): pass
    def get_parameter(self, name):
        p = MagicMock()
        p.value = "/dev/video0"
        return p
    def create_publisher(self, msg_type, topic, qos): return MagicMock()


sys.modules['gi'] = MagicMock()
sys.modules['gi.repository'] = MagicMock()
sys.modules['pyds'] = MagicMock()
sys.modules['rclpy'] = MagicMock()
sys.modules['rclpy.node'] = MagicMock()
sys.modules['rclpy.node'].Node = DummyNode
sys.modules['std_msgs.msg'] = MagicMock()
sys.modules['vision_msgs.msg'] = MagicMock()
sys.modules['common'] = MagicMock()
sys.modules['common.is_aarch_64'] = MagicMock()
sys.modules['common.is_aarch_64'].is_aarch_64 = lambda: False
sys.modules['common.bus_call'] = MagicMock()
sys.modules['common.FPS'] = MagicMock()

with patch('builtins.open', mock_open(read_data='a;b;c')):
    from single_stream_pkg.single_stream_class import InferencePublisher


class TestSgie2Creation(unittest.TestCase):
    def test_sgie2_creation_failure_is_reported(self):
        """A failure creating sgie2 must be reported, not silently ignored."""
        captured_stderr = StringIO()

        def make_element(factory, name):
            element = MagicMock()
            element.__bool__ = lambda self: True
            if name == "secondary2-nvinference-engine":
                return None
            return element

        with patch('single_stream_pkg.single_stream_class.sys.stderr', captured_stderr):
            with patch('single_stream_pkg.single_stream_class.Gst') as mock_gst:
                mock_gst.ElementFactory.make.side_effect = make_element
                mock_gst.Caps.from_string.return_value = MagicMock()

                with self.assertRaises(AttributeError):
                    InferencePublisher()

        self.assertIn(" Unable to make sgie2 ", captured_stderr.getvalue())

