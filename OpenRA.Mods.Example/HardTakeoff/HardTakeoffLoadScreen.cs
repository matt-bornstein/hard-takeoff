using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Threading;
using OpenRA.Graphics;
using OpenRA.Mods.Common.LoadScreens;
using OpenRA.Mods.Common.Widgets;
using OpenRA.Primitives;

namespace OpenRA.Mods.Example.HardTakeoff
{
	public sealed class HardTakeoffLoadScreen : SheetLoadScreen
	{
		[FluentReference]
		const string Loading = "loadscreen-loading";
		const int LogoSize = 256;
		const int StripeX = 256;
		const int StripeWidth = 512;

		float2 stripePos, stripeSize, logoPos;
		Sprite stripe, logo;

		Sheet lastSheet;
		int lastDensity;
		Size lastResolution;

		string[] messages = Array.Empty<string>();

		bool introPlayed;

		public override void Init(ModData modData, Dictionary<string, string> info)
		{
			base.Init(modData, info);
			messages = FluentProvider.GetMessage(Loading).Split(',').Select(x => x.Trim()).ToArray();
		}

		public override void DisplayInner(Renderer r, Sheet s, int density)
		{
			if (s != lastSheet || density != lastDensity)
			{
				lastSheet = s;
				lastDensity = density;
				logo = CreateSprite(s, density, new Rectangle(0, 0, LogoSize, LogoSize));
				stripe = CreateSprite(s, density, new Rectangle(StripeX, 0, StripeWidth, LogoSize));
			}

			if (r.Resolution != lastResolution)
			{
				lastResolution = r.Resolution;
				stripePos = new float2(0, lastResolution.Height / 2 - LogoSize / 2);
				stripeSize = new float2(lastResolution.Width, LogoSize);
				logoPos = new float2(lastResolution.Width / 2 - LogoSize / 2, lastResolution.Height / 2 - LogoSize / 2);
			}

			if (stripe != null)
				WidgetUtils.DrawSprite(stripe, stripePos, stripeSize);

			if (logo != null)
				r.RgbaSpriteRenderer.DrawSprite(logo, logoPos);

			if (r.Fonts != null && messages.Length > 0)
			{
				var text = messages.Random(Game.CosmeticRandom);
				var textSize = r.Fonts["Bold"].Measure(text);
				r.Fonts["Bold"].DrawText(text, new float2(r.Resolution.Width - textSize.X - 20, r.Resolution.Height - textSize.Y - 20), Color.White);
			}
		}

		public override bool BeforeLoad()
		{
			if (!introPlayed)
			{
				introPlayed = true;
				PlayIntro();
			}

			return base.BeforeLoad();
		}

		void PlayIntro()
		{
#if BROWSER
			Console.WriteLine("Skipping Hard Takeoff desktop intro in browser build.");
			return;
#else
			if (Environment.GetEnvironmentVariable("HARDTAKEOFF_SKIP_INTRO") == "1")
				return;

			var videoPath = ResolveIntroPath();
			if (videoPath == null)
				return;

			if (!NativeIntro.TryOpen(videoPath, out var videoWidth, out var videoHeight, out var duration))
			{
				Console.WriteLine($"Hard Takeoff intro could not be opened: {videoPath}");
				return;
			}

			Console.WriteLine($"Playing Hard Takeoff intro: {videoWidth}x{videoHeight}, {duration:0.00}s");

			var textureWidth = Exts.NextPowerOf2(videoWidth);
			var textureHeight = Exts.NextPowerOf2(videoHeight);
			var frame = new byte[videoWidth * videoHeight * 4];
			var texture = new byte[textureWidth * textureHeight * 4];

			Sheet sheet = null;
			try
			{
				sheet = new Sheet(SheetType.BGRA, new Size(textureWidth, textureHeight));
				sheet.GetTexture().ScaleFilter = TextureScaleFilter.Linear;
				var sprite = new Sprite(sheet, new Rectangle(0, 0, videoWidth, videoHeight), TextureChannel.RGBA);
				var input = new IntroInputHandler(Game.RunTime + 1000);
				var timer = Stopwatch.StartNew();
				if (!NativeIntro.TryStartAudio())
					Console.WriteLine("Hard Takeoff intro audio could not be started.");

				while (timer.Elapsed.TotalSeconds < duration && !input.SkipRequested)
				{
					var seconds = timer.Elapsed.TotalSeconds;
					if (NativeIntro.TryCopyFrame(seconds, frame))
					{
						CopyFrameIntoTexture(frame, texture, videoWidth, videoHeight, textureWidth);
						sheet.GetTexture().SetData(texture, textureWidth, textureHeight);
					}

					DrawFrame(sprite, input);
					Thread.Sleep(10);
				}

				if (input.SkipRequested && timer.Elapsed.TotalSeconds < duration)
					Console.WriteLine("Hard Takeoff intro skipped.");
				else
					Console.WriteLine("Hard Takeoff intro finished.");
			}
			finally
			{
				NativeIntro.Stop();
				sheet?.Dispose();
			}
#endif
		}

		// The intro mp4 lives at different on-disk locations depending on how the mod is launched:
		//   - Dev (./launch-game.sh):  EngineDir = ./engine,             mods at ./mods/
		//   - Packaged macOS .app:     EngineDir = Contents/Resources/,  mods at Contents/Resources/mods/
		// Try the packaged layout first (no parent traversal), then fall back to the dev layout,
		// then honor an explicit HARDTAKEOFF_INTRO_PATH override.
		static string ResolveIntroPath()
		{
			var overridePath = Environment.GetEnvironmentVariable("HARDTAKEOFF_INTRO_PATH");
			if (!string.IsNullOrEmpty(overridePath) && File.Exists(overridePath))
				return Path.GetFullPath(overridePath);

			string[] candidates =
			{
				Path.Combine(Platform.EngineDir, "mods", "hardtakeoff", "bits", "ui", "hard-takeoff.mp4"),
				Path.Combine(Platform.EngineDir, "..", "mods", "hardtakeoff", "bits", "ui", "hard-takeoff.mp4"),
			};

			foreach (var candidate in candidates)
			{
				var resolved = Path.GetFullPath(candidate);
				if (File.Exists(resolved))
					return resolved;
			}

			Console.WriteLine("Hard Takeoff intro not found. Searched:");
			foreach (var candidate in candidates)
				Console.WriteLine($"  {Path.GetFullPath(candidate)}");

			return null;
		}

		static void CopyFrameIntoTexture(byte[] frame, byte[] texture, int width, int height, int textureWidth)
		{
			Array.Clear(texture, 0, texture.Length);
			var sourceStride = width * 4;
			var targetStride = textureWidth * 4;
			for (var y = 0; y < height; y++)
				Array.Copy(frame, y * sourceStride, texture, y * targetStride, sourceStride);
		}

		static void DrawFrame(Sprite sprite, IInputHandler input)
		{
			var r = Game.Renderer;
			var resolution = r.Resolution;
			var scale = Math.Min((float)resolution.Width / sprite.Size.X, (float)resolution.Height / sprite.Size.Y);
			var size = new float2((int)(sprite.Size.X * scale), (int)(sprite.Size.Y * scale));
			var origin = new float2((resolution.Width - size.X) / 2, (resolution.Height - size.Y) / 2);

			r.BeginUI();
			r.RgbaColorRenderer.FillRect(new float3(0, 0, 0), new float3(resolution.Width, resolution.Height, 0), Color.Black);
			WidgetUtils.DrawSprite(sprite, origin, size);
			r.EndFrame(input);
		}
	}
}
