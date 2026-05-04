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
	[Desc("Grants a prerequisite token to the owner whenever their PowerManager",
		" reports PowerState.Normal (i.e. ExcessPower >= 0). Used to gate AGI on",
		" the player not being in low/critical power.")]
	public class GrantPrerequisiteOnPositivePowerInfo : TraitInfo, ITechTreePrerequisiteInfo, Requires<PowerManagerInfo>
	{
		[FieldLoader.Require]
		[Desc("The prerequisite token granted while power is positive.")]
		public readonly string Prerequisite = null;

		IEnumerable<string> ITechTreePrerequisiteInfo.Prerequisites(ActorInfo info)
		{
			yield return Prerequisite;
		}

		public override object Create(ActorInitializer init) { return new GrantPrerequisiteOnPositivePower(init.Self, this); }
	}

	public class GrantPrerequisiteOnPositivePower : ITechTreePrerequisite, ITick, INotifyCreated
	{
		readonly GrantPrerequisiteOnPositivePowerInfo info;
		readonly string[] grantedTokens;
		static readonly string[] EmptyTokens = Array.Empty<string>();

		bool granted;
		PowerManager power;
		TechTree techTree;

		public GrantPrerequisiteOnPositivePower(Actor self, GrantPrerequisiteOnPositivePowerInfo info)
		{
			this.info = info;
			grantedTokens = new[] { info.Prerequisite };
		}

		public IEnumerable<string> ProvidesPrerequisites => granted ? grantedTokens : EmptyTokens;

		void INotifyCreated.Created(Actor self)
		{
			power = self.Trait<PowerManager>();
			techTree = self.Trait<TechTree>();
		}

		void ITick.Tick(Actor self)
		{
			var shouldGrant = power.PowerState == PowerState.Normal;
			if (shouldGrant != granted)
			{
				granted = shouldGrant;
				techTree?.ActorChanged(self);
			}
		}
	}
}
