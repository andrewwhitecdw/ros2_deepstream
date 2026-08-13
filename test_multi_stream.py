import unittest
from unittest.mock import patch, MagicMock


class TestMultiStreamCleanup(unittest.TestCase):
    def test_cleanup_when_pipeline_raises(self):
        """Regression test: cleanup must happen even if start_pipeline raises."""
        from multi_stream_pkg.multi_stream_pkg import multi_stream as ms

        with patch.object(ms.rclpy, 'init') as mock_init, \
             patch.object(ms.rclpy, 'shutdown') as mock_shutdown, \
             patch.object(ms, 'InferencePublisher') as MockPublisher:
            node = MagicMock()
            node.start_pipeline.side_effect = RuntimeError('pipeline failed')
            MockPublisher.return_value = node

            with self.assertRaisesRegex(RuntimeError, 'pipeline failed'):
                ms.main()

        mock_init.assert_called_once()
        node.destroy_node.assert_called_once()
        mock_shutdown.assert_called_once()

if __name__ == '__main__':
