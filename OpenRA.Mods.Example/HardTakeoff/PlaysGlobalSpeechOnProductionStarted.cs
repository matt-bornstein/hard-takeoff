#region Copyright & License Information
/*
 * Copyright (c) The Hard Takeoff authors. Licensed under the GNU General
 * Public License as published by the Free Software Foundation, either
 * version 3 of the License, or (at your option) any later version. For
 * more information, see COPYING.
 */
#endregion

using System.Collections.Generic;
using System.Linq;
using OpenRA.Mods.Common.Traits;
using OpenRA.Traits;

namespace OpenRA.Mods.Example.HardTakeoff
{
	[TraitLocation(SystemActors.Player)]
	[Desc("Polls the owning player's production queues each tick. The first time",
		" any item whose name is in ActorTypes appears in any queue, fires the configured",
		" Speech notification on every non-spectator player and pushes a transient text line.",
		" Used to broadcast 'AGI in training' globally as soon as a player queues an AGI.")]
	public class PlaysGlobalSpeechOnProductionStartedInfo : TraitInfo
	{
		[FieldLoader.Require]
		[Desc("Actor type names that trigger the announcement when they first appear",
			" in one of the owner's production queues.")]
		public readonly HashSet<string> ActorTypes = new();

		[NotificationReference("Speech")]
		[Desc("Speech notification key (must exist under Speech.Notifications in audio/notifications.yaml).")]
		public readonly string Notification = null;

		[FluentReference(optional: true)]
		[Desc("Fluent key for the on-screen transient text notification fired alongside the speech.")]
		public readonly string TextNotification = null;

		public override object Create(ActorInitializer init) { return new PlaysGlobalSpeechOnProductionStarted(init.Self, this); }
	}

	public class PlaysGlobalSpeechOnProductionStarted : ITick
	{
		readonly PlaysGlobalSpeechOnProductionStartedInfo info;
		readonly Player owner;

		readonly HashSet<string> announcedTypes = new();

		public PlaysGlobalSpeechOnProductionStarted(Actor self, PlaysGlobalSpeechOnProductionStartedInfo info)
		{
			this.info = info;
			owner = self.Owner;
		}

		void ITick.Tick(Actor self)
		{
			if (announcedTypes.Count == info.ActorTypes.Count)
				return;

			var queues = owner.PlayerActor.TraitsImplementing<ProductionQueue>();
			foreach (var queue in queues)
			{
				if (queue.IsTraitDisabled)
					continue;

				foreach (var item in queue.AllQueued())
				{
					if (!info.ActorTypes.Contains(item.Item))
						continue;

					if (!announcedTypes.Add(item.Item))
						continue;

					Announce(self.World);
				}
			}
		}

		void Announce(World world)
		{
			var rules = world.Map.Rules;

			foreach (var player in world.Players)
			{
				if (player.NonCombatant || !player.Playable)
					continue;

				if (!string.IsNullOrEmpty(info.Notification))
					Game.Sound.PlayNotification(rules, player, "Speech", info.Notification, player.Faction.InternalName);
			}

			if (!string.IsNullOrEmpty(info.TextNotification))
				TextNotificationsManager.AddTransientLine(world.LocalPlayer, info.TextNotification);
		}
	}
}
