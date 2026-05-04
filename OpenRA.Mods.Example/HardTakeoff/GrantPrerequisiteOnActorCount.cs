#region Copyright & License Information
/*
 * Copyright (c) The Hard Takeoff authors. Licensed under the GNU General
 * Public License as published by the Free Software Foundation, either
 * version 3 of the License, or (at your option) any later version. For
 * more information, see COPYING.
 */
#endregion

using System;
using System.Collections.Generic;
using OpenRA.Mods.Common.Traits;
using OpenRA.Traits;

namespace OpenRA.Mods.Example.HardTakeoff
{
	[TraitLocation(SystemActors.Player)]
	[Desc("Grants a prerequisite token to the owner once they own at least Minimum",
		" living actors of the listed types. If RequireFunctional is true, only counts",
		" actors that are still granting the CountedPrerequisite token (which should be",
		" attached via a ConditionalTrait such as ProvidesPrerequisite with",
		" `RequiresCondition: !disabled`), so unpowered or disabled buildings are excluded.")]
	public class GrantPrerequisiteOnActorCountInfo : TraitInfo, ITechTreePrerequisiteInfo
	{
		[FieldLoader.Require]
		[Desc("The prerequisite token granted when Minimum count is met.")]
		public readonly string Prerequisite = null;

		[FieldLoader.Require]
		[Desc("Actor type names that count toward the threshold.")]
		public readonly HashSet<string> ActorTypes = new();

		[Desc("Minimum number of matching actors required.")]
		public readonly int Minimum = 1;

		[Desc("If true, an actor only counts when its ITechTreePrerequisite traits currently",
			" emit CountedPrerequisite. This lets us exclude disabled (e.g. unpowered)",
			" buildings by hanging a ConditionalTrait on the building.")]
		public readonly bool RequireFunctional = false;

		[Desc("Prerequisite token used as the per-actor 'still functional' signal.",
			" Only consulted when RequireFunctional is true.")]
		public readonly string CountedPrerequisite = null;

		IEnumerable<string> ITechTreePrerequisiteInfo.Prerequisites(ActorInfo info)
		{
			yield return Prerequisite;
		}

		public override object Create(ActorInitializer init) { return new GrantPrerequisiteOnActorCount(init.Self, this); }
	}

	public class GrantPrerequisiteOnActorCount : ITechTreePrerequisite, ITick, INotifyCreated
	{
		readonly GrantPrerequisiteOnActorCountInfo info;
		readonly Player owner;
		readonly string[] grantedTokens;
		static readonly string[] EmptyTokens = Array.Empty<string>();

		bool granted;
		TechTree techTree;

		public GrantPrerequisiteOnActorCount(Actor self, GrantPrerequisiteOnActorCountInfo info)
		{
			this.info = info;
			owner = self.Owner;
			grantedTokens = new[] { info.Prerequisite };
		}

		public IEnumerable<string> ProvidesPrerequisites => granted ? grantedTokens : EmptyTokens;

		void INotifyCreated.Created(Actor self)
		{
			techTree = self.Owner.PlayerActor.Trait<TechTree>();
		}

		void ITick.Tick(Actor self)
		{
			var count = 0;
			foreach (var actor in self.World.Actors)
			{
				if (actor.Owner != owner)
					continue;

				if (actor.IsDead || !actor.IsInWorld)
					continue;

				if (!info.ActorTypes.Contains(actor.Info.Name))
					continue;

				if (info.RequireFunctional && !string.IsNullOrEmpty(info.CountedPrerequisite))
				{
					var stillFunctional = false;
					foreach (var p in actor.TraitsImplementing<ITechTreePrerequisite>())
					{
						foreach (var token in p.ProvidesPrerequisites)
						{
							if (token == info.CountedPrerequisite)
							{
								stillFunctional = true;
								break;
							}
						}

						if (stillFunctional)
							break;
					}

					if (!stillFunctional)
						continue;
				}

				count++;
				if (count >= info.Minimum)
					break;
			}

			var shouldGrant = count >= info.Minimum;
			if (shouldGrant != granted)
			{
				granted = shouldGrant;
				techTree?.ActorChanged(self);
			}
		}
	}
}
