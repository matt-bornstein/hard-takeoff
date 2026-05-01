namespace OpenRA.Mods.Example.HardTakeoff
{
	sealed class IntroInputHandler : IInputHandler
	{
		readonly long ignoreInputBefore;

		public IntroInputHandler(long ignoreInputBefore)
		{
			this.ignoreInputBefore = ignoreInputBefore;
		}

		public bool SkipRequested { get; private set; }

		public void ModifierKeys(Modifiers mods) { }
		public void OnTextInput(string text) { }
		public void OnMouseInput(MouseInput input) { }

		public void OnKeyInput(KeyInput input)
		{
			if (Game.RunTime < ignoreInputBefore)
				return;

			if (input.Event != KeyInputEvent.Down)
				return;

			if (input.Key == Keycode.ESCAPE || input.Key == Keycode.RETURN ||
				input.Key == Keycode.KP_ENTER || input.Key == Keycode.SPACE)
				SkipRequested = true;
		}
	}
}
