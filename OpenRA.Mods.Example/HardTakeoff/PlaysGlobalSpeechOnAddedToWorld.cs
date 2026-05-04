#region Copyright & License Information
/*
 * Copyright (c) The Hard Takeoff authors. Licensed under the GNU General
 * Public License as published by the Free Software Foundation, either
 * version 3 of the License, or (at your option) any later version. For
 * more information, see COPYING.
 */
#endregion

using OpenRA.Mods.Common.Traits;
using OpenRA.Traits;

namespace OpenRA.Mods.Example.HardTakeoff
{
	[Desc("Plays a Speech notification on every non-spectator player the moment",
		" this actor is added to the world. Used to broadcast AGI lifecycle cues",
		" (RSI Nexus online, Singularity achieved) globally.")]
	public class PlaysGlobalSpeechOnAddedToWorldInfo : TraitInfo
	{
		[NotificationReference("Speech")]
		[Desc("Speech notification key (must exist under Speech.Notifications in audio/notifications.yaml).")]
		public readonly string Notification = null;

		[FluentReference(optional: true)]
		[Desc("Fluent key for the on-screen transient text notification fired alongside the speech.")]
		public readonly string TextNotification = null;

		public override object Create(ActorInitializer init) { return new PlaysGlobalSpeechOnAddedToWorld(this); }
	}

	public class PlaysGlobalSpeechOnAddedToWorld : INotifyAddedToWorld
	{
		readonly PlaysGlobalSpeechOnAddedToWorldInfo info;

		public PlaysGlobalSpeechOnAddedToWorld(PlaysGlobalSpeechOnAddedToWorldInfo info)
		{
			this.info = info;
		}

		void INotifyAddedToWorld.AddedToWorld(Actor self)
		{
			var rules = self.World.Map.Rules;

			foreach (var player in self.World.Players)
			{
				if (player.NonCombatant || !player.Playable)
					continue;

				if (!string.IsNullOrEmpty(info.Notification))
					Game.Sound.PlayNotification(rules, player, "Speech", info.Notification, player.Faction.InternalName);
			}

			if (!string.IsNullOrEmpty(info.TextNotification))
				TextNotificationsManager.AddTransientLine(self.World.LocalPlayer, info.TextNotification);
		}
	}
}
