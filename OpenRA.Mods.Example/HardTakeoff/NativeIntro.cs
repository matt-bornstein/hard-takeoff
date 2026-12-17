using System;
#if !BROWSER
using System.Runtime.InteropServices;
#endif

namespace OpenRA.Mods.Example.HardTakeoff
{
	static class NativeIntro
	{
#if BROWSER
		public static bool TryOpen(string path, out int width, out int height, out double duration)
		{
			width = 0;
			height = 0;
			duration = 0;
			return false;
		}

		public static bool TryStartAudio()
		{
			return false;
		}

		public static bool TryCopyFrame(double seconds, byte[] buffer)
		{
			return false;
		}

		public static void Stop()
		{
		}
#else
		[DllImport("HardTakeoffIntro", EntryPoint = "ht_intro_open")]
		static extern int Open(string path, out int width, out int height, out double duration);

		[DllImport("HardTakeoffIntro", EntryPoint = "ht_intro_start_audio")]
		static extern int StartAudio();

		[DllImport("HardTakeoffIntro", EntryPoint = "ht_intro_copy_frame")]
		static extern int CopyFrame(double seconds, byte[] buffer, int bufferSize);

		[DllImport("HardTakeoffIntro", EntryPoint = "ht_intro_stop")]
		static extern void StopNative();

		public static bool TryOpen(string path, out int width, out int height, out double duration)
		{
			width = 0;
			height = 0;
			duration = 0;

			if (Platform.CurrentPlatform != PlatformType.OSX)
				return false;

			try
			{
				return Open(path, out width, out height, out duration) == 0;
			}
			catch (DllNotFoundException)
			{
				return false;
			}
			catch (EntryPointNotFoundException)
			{
				return false;
			}
		}

		public static bool TryStartAudio()
		{
			try
			{
				return StartAudio() == 0;
			}
			catch
			{
				return false;
			}
		}

		public static bool TryCopyFrame(double seconds, byte[] buffer)
		{
			try
			{
				return CopyFrame(seconds, buffer, buffer.Length) >= 0;
			}
			catch
			{
				return false;
			}
		}

		public static void Stop()
		{
			try
			{
				StopNative();
			}
			catch { }
		}
#endif
	}
}
